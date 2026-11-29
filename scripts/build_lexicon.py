"""Build reference/lexicon.json: every relic effect and curse text in Nightreign.

The texts come from the game's own tables, as exported with SmithBox by
ParaphrazeTutorials/nightreign-data-tools, at a pinned commit:

  - Data/reliquary.json: every effect that can roll on a random relic, with its relic
    type (Standard / Depth Of Night / Both), whether it is a curse, its in-game category
    and self-stacking value;
  - AttachEffectName.csv: the game's text for every effect. Each text in the lexicon
    must appear here verbatim.

Effects that exist only on fixed relics (remembrance, Nightlord, shop) are not in
reliquary.json. They are taken from reference/fixed-relics.json and checked against
AttachEffectName.csv. Texts newer than the export, or reworded since, come from
reference/lexicon-patches.json, each with its evidence.

Usage:
  uv run scripts/build_lexicon.py           # (re)write reference/lexicon.json
  uv run scripts/build_lexicon.py --check   # exit 1 if the committed file is stale
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "ParaphrazeTutorials/nightreign-data-tools"
COMMIT = "dafcb2de9837b58cef64960b672d21e3841b0abe"
GAME_FILES_DATE = "2025-12-29"
RELIQUARY = "Data/reliquary.json"
EFFECT_NAMES = "downloads/reliquary/gamefiles/AttachEffectName.csv"
KINDS = {"Standard": "standard", "Depth Of Night": "deep", "Both": "both"}
TAG_RE = re.compile(r"^\[(\w+)\]")


def fetch(path: str) -> bytes:
    url = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/{path}"
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def effect_names(csv_bytes: bytes) -> set[str]:
    rows = csv.DictReader(io.StringIO(csv_bytes.decode("utf-8-sig")))
    return {r["Text"].strip() for r in rows if r["Text"] and r["Text"].strip()}


def _effect(text, kind, category, self_stacking, rollable, source):
    m = TAG_RE.match(text)
    return {"text": text, "kind": kind, "nightfarer": m.group(1) if m else None,
            "category": category, "self_stacking": self_stacking, "rollable": rollable,
            "source": source}


def build(reliquary: list[dict], effect_names: set[str], fixed: list[dict], patches: dict,
          source: dict) -> dict:
    """The lexicon dict. Raises ValueError naming the first text that fails a check."""
    effects, curses = {}, set()
    for r in reliquary:
        text = r["EffectDescription"]
        if text not in effect_names:
            raise ValueError(f"reliquary.json text not in AttachEffectName: {text!r}")
        if r["Curse"] == "1":
            curses.add(text)
            continue
        effects[text] = _effect(text, KINDS[r["RelicType"]], r["EffectCategory"],
                                int(r["SelfStacking"]), True, "game")

    for p in patches.get("replace", []):
        old = effects.pop(p["old"], None)
        if old is None:
            raise ValueError(f"lexicon patch replaces a text the source lacks: {p['old']!r}")
        effects[p["new"]] = _effect(p["new"], old["kind"], old["category"],
                                    old["self_stacking"], old["rollable"], "patch")
    for p in patches.get("add", []):
        if p["text"] in effects:
            raise ValueError(f"lexicon patch adds a text the source has: {p['text']!r}")
        effects[p["text"]] = _effect(p["text"], p["kind"], p["category"], None, True, "patch")

    for relic in fixed:
        for e in relic["effects"]:
            text = e["text"]
            if text in effects:
                continue
            if text not in effect_names:
                raise ValueError(f"fixed-relic effect not in the game texts: {text!r}")
            effects[text] = _effect(text, relic["kind"], None, None, False, "game")

    return {"version": 1, "source": source,
            "effects": [effects[t] for t in sorted(effects)],
            "curses": sorted(curses)}


def load_lexicon(path: Path) -> dict:
    return json.loads(Path(path).read_text())


def render(lexicon: dict) -> str:
    return json.dumps(lexicon, indent=1, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "reference" / "lexicon.json")
    ap.add_argument("--fixed", type=Path, default=ROOT / "reference" / "fixed-relics.json")
    ap.add_argument("--patches", type=Path, default=ROOT / "reference" / "lexicon-patches.json")
    ap.add_argument("--check", action="store_true", help="exit 1 if --out is not up to date")
    args = ap.parse_args(argv)

    lexicon = build(json.loads(fetch(RELIQUARY)), effect_names(fetch(EFFECT_NAMES)),
                    json.loads(args.fixed.read_text())["relics"],
                    json.loads(args.patches.read_text()),
                    {"repo": f"https://github.com/{REPO}", "commit": COMMIT,
                     "game_files_date": GAME_FILES_DATE})
    text = render(lexicon)
    if args.check:
        if not args.out.exists() or args.out.read_text() != text:
            print(f"{args.out} is stale: run uv run scripts/build_lexicon.py", file=sys.stderr)
            return 1
        return 0
    args.out.write_text(text)
    print(f"{args.out}: {len(lexicon['effects'])} effects, {len(lexicon['curses'])} curses",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
