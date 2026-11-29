"""Shared build-file format: the loadouts a scoring script found, as JSON.

Every scoring script takes `--json PATH` (see add_args). Each run records the
best `--json-top` loadouts per vessel. A build file holds relic ids only; the
relic DB (mfk-relicdb.json) is the source of truth for what each relic is.

Format (version 1):

    {
      "format": 1,
      "name": "guardian-guard-tank",          # file stem
      "nightfarer": "Guardian",
      "writeup": "guardian-guard-tank.md",    # in builds/, or null
      "runs": [                               # one per variant written into the file
        {"variant": "0 curses", "script": "scripts/guardian_sustain.py",
         "args": ["--max-curses", "0"], "generated_at": "...", "relic_scan": "...",
         "scorer": {"config": "guardian_sustain", "params": {}}}   # how to re-score these loadouts
      ],
      "loadouts": [
        {"variant": "0 curses", "vessel": "Guardian's Chalice", "rank": 1,
         "normal_colors": "BYW", "deep_colors": "RBY",
         "normal": ["R01922", "R00156", "R00823"], "deep": [...],   # slot order; null = empty
         "score": {"damage": 1.0, "sustain": 2.0, "utility": 3.0, "penalties": -1.0, "total": 5.0}}
      ]
    }

Writing with `--json-variant LABEL` replaces only that variant's run and
loadouts in an existing file, so a writeup that compares several runs (e.g.
`--max-curses 0` and `1`) can collect all of them in one file.
"""
import datetime as dt
import json
import sys
from pathlib import Path

FORMAT = 1
ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "mfk-relicdb.json"
PARTS = ("damage", "sustain", "utility", "penalties")
JSON_FLAGS = {"--json", "--json-variant", "--json-top"}
RUN_FLAGS = JSON_FLAGS | {"--jobs"}  # flags (with a value) that don't change results: not recorded


def add_args(ap):
    g = ap.add_argument_group("build file")
    g.add_argument("--json", metavar="PATH", help="write the best loadouts per vessel to this build file")
    g.add_argument("--json-variant", metavar="LABEL", help="variant label; replaces only this variant in PATH")
    g.add_argument("--json-top", type=int, default=1, metavar="N", help="loadouts per vessel to write (default 1)")


def _script_args(argv):
    """argv without the build-file and parallelism flags."""
    out, skip = [], False
    for a in argv:
        if skip:
            skip = False
        elif a in RUN_FLAGS:
            skip = True
        elif a.split("=", 1)[0] not in RUN_FLAGS:
            out.append(a)
    return out


def _relic_scan():
    scans = json.loads(DB.read_text()).get("scans") or []
    return scans[-1]["scan_id"] if scans else None


def _ids(relics):
    return [r.id if r is not None else None for r in relics]


class Collector:
    """Gathers loadouts during a script's vessel loop; write() saves them.

    Does nothing unless the script was run with --json.
    """

    def __init__(self, args, nightfarer, scorer=None):
        self.args = args
        self.nightfarer = nightfarer
        self.scorer = scorer  # {"config", "params"} that scored these loadouts
        self.loadouts = []

    def add(self, vessel, normal, deep, results, breakdown):
        """Record the top results for one vessel.

        `results` is the script's ranked list of (total, normal_relics, deep_relics);
        `breakdown(relics)` returns the four-part score dict for six relics.
        """
        if not self.args.json:
            return
        for rank, (_, n, d) in enumerate(results[: self.args.json_top], 1):
            parts = breakdown(list(n) + list(d))
            score = {k: round(float(parts.get(k, 0.0)), 2) for k in PARTS}
            score["total"] = round(sum(float(v) for v in parts.values()), 2)
            self.loadouts.append({
                "variant": self.args.json_variant,
                "vessel": vessel,
                "rank": rank,
                "normal_colors": normal,
                "deep_colors": deep,
                "normal": _ids(n),
                "deep": _ids(d),
                "score": score,
            })

    def write(self):
        if not self.args.json:
            return
        path = Path(self.args.json)
        variant = self.args.json_variant
        build = {"format": FORMAT, "runs": [], "loadouts": []}
        if path.exists():
            old = json.loads(path.read_text())
            if variant is not None:
                build["runs"] = [r for r in old.get("runs", []) if r.get("variant") != variant]
                build["loadouts"] = [lo for lo in old.get("loadouts", []) if lo.get("variant") != variant]
        writeup = ROOT / "builds" / f"{path.stem}.md"
        build.update({
            "format": FORMAT,
            "name": path.stem,
            "nightfarer": self.nightfarer,
            "writeup": writeup.name if writeup.exists() else None,
        })
        script = Path(sys.argv[0]).resolve()
        try:
            script = script.relative_to(ROOT)
        except ValueError:
            pass
        build["runs"].append({
            "variant": variant,
            "script": str(script),
            "args": _script_args(sys.argv[1:]),
            "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "relic_scan": _relic_scan(),
            "scorer": self.scorer,
        })
        order = {r["variant"]: i for i, r in enumerate(build["runs"])}
        build["loadouts"] = sorted(
            build["loadouts"] + self.loadouts,
            key=lambda lo: (order.get(lo["variant"], 0), -lo["score"]["total"], lo["rank"]),
        )
        # Keep keys in a stable, readable order.
        build = {k: build[k] for k in ("format", "name", "nightfarer", "writeup", "runs", "loadouts")}
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(build, indent=2) + "\n")
        print(f"wrote {len(self.loadouts)} loadouts to {path}", file=sys.stderr)
