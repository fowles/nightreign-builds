"""Shared command line for every config: search each vessel, print, write build files.

Each scoring script is a thin wrapper: `run("<config>")`. Config params become
flags (`min_isa` -> `--min-isa`); Build.add_args can customize them.
"""
import argparse
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import buildfile

from . import config_class
from .model import RALLY
from .relics import load_relics
from .search import search


def format_parts(parts):
    return "  ".join(f"{k} {v:.1f}" for k, v in parts.items())


def parser(cls):
    ap = argparse.ArgumentParser(description=(cls.__doc__ or "").strip().splitlines()[0] if cls.__doc__ else None)
    d = cls.search_defaults
    ap.add_argument("--top", type=int, default=d.get("top", 3))
    ap.add_argument("--vessel")
    ap.add_argument("--max-curses", type=int, default=99, help="cap on total curses per loadout")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1,
                    help="vessels searched in parallel, one process each (default: CPU count; 1 = in this process)")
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
    plan = []  # (vessel, normal, deep, searchable)
    for name, (normal, deep) in build.vessels.items():
        if args.vessel and args.vessel != name:
            continue
        if not build.vessel_ok(normal, deep):
            continue
        plan.append((name, normal, deep, build.search_opts(args, relics, normal, deep) is not None))
    for name, normal, deep, res in _search_vessels(build, config_name, argv, args, relics, plan):
        if res is None:
            print(f"--- {name}  normal {normal}: can't hold the required relics")
            continue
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


def _search_vessels(build, config_name, argv, args, relics, plan):
    """(vessel, normal, deep, results or None) per plan entry, in plan order.

    With --jobs > 1 each vessel is searched in its own process. Search options
    hold lambdas, which don't pickle, so a worker rebuilds the config from the
    same command line and returns relic ids.
    """
    todo = [(name, normal, deep) for name, normal, deep, ok in plan if ok]
    jobs = min(args.jobs, len(todo))
    if jobs <= 1:
        for name, normal, deep, ok in plan:
            opts = build.search_opts(args, relics, normal, deep) if ok else None
            yield name, normal, deep, search(build, relics, normal, deep, opts) if ok else None
        return
    by_id = {r.id: r for r in relics}
    argv = list(sys.argv[1:] if argv is None else argv)
    with ProcessPoolExecutor(jobs) as pool:
        futures = {name: pool.submit(_search_ids, config_name, argv, name) for name, _, _ in todo}
        for name, normal, deep, ok in plan:
            if not ok:
                yield name, normal, deep, None
                continue
            res = futures[name].result()
            yield name, normal, deep, [(t, [by_id[i] for i in n], [by_id[i] for i in d]) for t, n, d in res]


_worker_builds = {}  # (config, argv) -> (build, args): reused across vessels in one worker


def _search_ids(config_name, argv, vessel):
    """Worker: search one vessel; (total, normal ids, deep ids) per loadout."""
    key = (config_name, tuple(argv))
    if key not in _worker_builds:
        cls = config_class(config_name)
        args = parser(cls).parse_args(argv)
        _worker_builds[key] = (cls.from_args(args), args)
    build, args = _worker_builds[key]
    relics = load_relics()
    normal, deep = build.vessels[vessel]
    res = search(build, relics, normal, deep, build.search_opts(args, relics, normal, deep))
    return [(t, [r.id for r in n], [r.id for r in d]) for t, n, d in res]


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2:])
