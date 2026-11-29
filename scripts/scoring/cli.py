"""Shared command line for every config: search each vessel, print, write build files.

Each scoring script is a thin wrapper: `run("<config>")`. Config params become
flags (`min_isa` -> `--min-isa`); Build.add_args can customize them.
"""
import argparse
import sys
from pathlib import Path

import buildfile

from . import config_class
from .model import RALLY
from .relics import load_relics
from .local import local_search
from .search import search


def format_parts(parts):
    return "  ".join(f"{k} {v:.1f}" for k, v in parts.items())


def parser(cls):
    ap = argparse.ArgumentParser(description=(cls.__doc__ or "").strip().splitlines()[0] if cls.__doc__ else None)
    d = cls.search_defaults
    ap.add_argument("--top", type=int, default=d.get("top", 3))
    ap.add_argument("--vessel")
    ap.add_argument("--per-slot", type=int, default=d.get("per_slot", 80))
    ap.add_argument("--keep", type=int, default=d.get("keep", 2000))
    ap.add_argument("--max-curses", type=int, default=99, help="cap on total curses per loadout")
    ap.add_argument("--algo", choices=("local", "split"), default="local",
                    help="split: rank each side's triples, cross the best; local: joint six-slot local search")
    buildfile.add_args(ap)
    cls.add_args(ap)
    return ap


def scorer_from_run(run):
    """{"config", "params"} for a build-file run; derived from its script and args if not recorded.

    Raises KeyError when the run's script has no config yet.
    """
    if run.get("scorer"):
        return run["scorer"]
    cls = config_class(Path(run["script"]).stem)
    ap = parser(cls)
    ap.exit_on_error = False
    ap.error = lambda message: (_ for _ in ()).throw(KeyError(f"{run['script']}: {message}"))
    try:
        args, extra = ap.parse_known_args(run.get("args", []))
    except argparse.ArgumentError as e:
        raise KeyError(f"{run['script']}: {e}") from e
    if extra:
        raise KeyError(f"{run['script']}: unknown args {extra}")
    try:
        return cls.from_args(args).scorer()
    except (TypeError, ValueError) as e:
        raise KeyError(f"{run['script']}: {e}") from e


def describe(build, total, n, d, normal, deep):
    six = list(n) + list(d)
    report = {}
    lines = [f"score {total:.1f}  ({format_parts(build.breakdown(six, report))})"]
    curses, dormant, flags = [], [], []
    for label, colors, rs in (("normal", normal, n), ("deep", deep, d)):
        for slot, r in zip(colors, rs):
            effs = "; ".join(e["text"] + (f" [curse: {e['curse']}]" if e["curse"] else "") for e in r.effects)
            lines.append(f"  {label} {slot}: {r.id} {r.name} ({r.color}) solo={build.solo(r):.1f} :: {effs}")
            curses += r.curses
            dormant += r.dormant
            flags += [f"{r.id}: {u}" for u in r.unverified]
    rally = [r.id for r in six if r.has(build.rally)]
    if build.rally == RALLY:
        lines.append(f"  rally: {rally or 'MISSING (non-negotiable for melee)'}")
    lines.append(f"  curses ({len(curses)}): {curses}")
    lines.append(f"  dormant: {dormant or 'none'}")
    lines.append(f"  unverified: {flags or 'none'}")
    for k, v in report.items():
        lines.append(f"  {k}: {v}")
    broken = build.broken(six)
    if broken:
        lines.append(f"  BROKEN REQUIREMENTS: {broken}")
    return "\n".join(lines)


def run(config_name, argv=None):
    cls = config_class(config_name)
    ap = parser(cls)
    args = ap.parse_args(argv)
    build = cls.from_args(args)
    if build.run_special(args):
        return
    relics = load_relics()
    out = buildfile.Collector(args, build.nightfarer, build.scorer())
    summary = []
    for name, (normal, deep) in build.vessels.items():
        if args.vessel and args.vessel != name:
            continue
        if not build.vessel_ok(normal, deep):
            continue
        opts = build.search_opts(args, relics, normal, deep)
        if opts is None:
            print(f"--- {name}  normal {normal}: can't hold the required relics")
            continue
        res = (local_search if args.algo == "local" else search)(build, relics, normal, deep, opts)
        if not res:
            print(f"=== {name}  normal {normal} / deep {deep}: no loadout meets the requirements\n")
            continue
        out.add(name, normal, deep, res, build.breakdown)
        best = list(res[0][1]) + list(res[0][2])
        summary.append((res[0][0], name, build.breakdown(best), build.summary_flags(best)))
        print(f"=== {name}  normal {normal} / deep {deep}")
        for total, n, d in res[: args.top]:
            print(describe(build, total, n, d, normal, deep))
        print()
    print("=== summary")
    for s, name, parts, flags in sorted(summary, key=lambda t: -t[0]):
        print(f"  {s:6.1f}  {name:32}  {format_parts(parts)}" + (f"  {flags}" if flags else ""))
    out.write()


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2:])
