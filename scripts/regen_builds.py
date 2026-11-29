"""Regenerate every builds/<name>.json by re-running the scoring scripts.

Usage: uv run scripts/regen_builds.py [--jobs N] [NAME ...]

RUNS lists, for each build writeup, the script runs it reports on. Each run
becomes a variant in the build file. Run this after the relic DB changes.
"""
import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# build name -> [(variant label, script, args)]
RUNS = {
    "duchess-twinblade": [
        ("Str swap", "duchess_twinblade", ["--need-str"]),
        ("score-maximizing", "duchess_twinblade", []),
    ],
    "executor-sleep": [
        ("3 Sleep + 1 ARD", "executor_sleep", ["--min-engine", "4", "--min-sleep", "3"]),
        ("any Sleep/ARD mix", "executor_sleep", ["--min-engine", "4", "--min-sleep", "1"]),
    ],
    "guardian-guard-tank": [
        ("0 curses", "guardian_sustain", ["--max-curses", "0"]),
        ("1 curse", "guardian_sustain", ["--max-curses", "1"]),
    ],
    "guardian-poke": [
        ("3 ISA", "guardian_poke", ["--min-isa", "3"]),
        ("2 ISA", "guardian_poke", ["--min-isa", "2"]),
    ],
    "guardian-sustain": [("default", "guardian_sustain", [])],
    "ironeye-affinity": [("default", "ironeye", ["--build", "affinity"])],
    "ironeye-isa": [("4 ISA", "ironeye", ["--build", "isa", "--min-isa", "4"])],
    "ironeye-poison": [("default", "ironeye", ["--build", "poison"])],
    "raider-charged-sustain": [("default", "raider_charged", [])],
    "raider-dregs": [
        ("default", "raider_dregs", []),
        ("rally +2", "raider_dregs", ["--min-rally", "2"]),
    ],
    "raider-fists": [("default", "raider_fists", [])],
    "revenant-beast-claw": [("3 focus", "revenant_incant", ["--build", "beast", "--min-focus", "3"])],
    "revenant-fire": [
        ("Dragonfire", "revenant_incant", ["--build", "dragonfire", "--min-focus", "3"]),
        ("O, Flame!", "revenant_incant", ["--build", "oflame", "--min-focus", "3"]),
    ],
    "revenant-holy": [("3 focus", "revenant_incant", ["--build", "holy", "--min-focus", "3"])],
    "revenant-incantation": [("default", "revenant_incant", ["--build", "general"])],
    "revenant-lightning": [("3 focus", "revenant_incant", ["--build", "lightning", "--min-focus", "3"])],
    "undertaker-successive": [
        ("hammer", "undertaker_successive", ["--weapon", "hammer"]),
        ("dual hammers", "undertaker_successive", ["--weapon", "dual"]),
    ],
    "undertaker-successive-curved": [("default", "undertaker_successive", ["--weapon", "curved"])],
    "undertaker-successive-fist": [("default", "undertaker_successive", ["--weapon", "fist"])],
    "undertaker-successive-twinblade": [("default", "undertaker_successive", ["--weapon", "twinblade"])],
    "wylder-skill": [("default", "wylder_skill", [])],
}


def run(script, args, out, variant, jobs):
    cmd = [sys.executable, "-I", str(ROOT / "scripts" / f"{script}.py"), *args,
           "--json", str(out), "--json-variant", variant, "--jobs", str(jobs)]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    return proc.returncode, proc.stderr.strip().splitlines()[-1:] if proc.stderr else []


def regen(name, dest, vessel_jobs):
    """Rebuild one build file from scratch, its variants in RUNS order.

    Variants of one build run one after another (they share the output file).
    """
    out = dest / f"{name}.json"
    tmp = dest / ".regen" / f"{name}.json"  # same file name, so the build keeps its name
    tmp.parent.mkdir(exist_ok=True)
    tmp.unlink(missing_ok=True)
    for variant, script, args in RUNS[name]:
        code, tail = run(script, args, tmp, variant, vessel_jobs)
        if code:
            tmp.unlink(missing_ok=True)
            return f"FAILED {name} [{variant}]: {' '.join(tail)}"
    tmp.replace(out)
    return f"ok {name}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*", help="builds to regenerate (default: all)")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--out", type=Path, default=ROOT / "builds", help="directory to write build files to")
    args = ap.parse_args()
    names = args.names or list(RUNS)
    unknown = [n for n in names if n not in RUNS]
    if unknown:
        ap.error(f"unknown builds: {unknown}")
    # Each build searches its vessels in parallel too; split the cores between the builds.
    vessel_jobs = max(1, (os.cpu_count() or 1) // args.jobs)
    failed = False
    with ThreadPoolExecutor(args.jobs) as pool:
        for msg in pool.map(lambda n: regen(n, args.out, vessel_jobs), names):
            print(msg)
            failed = failed or msg.startswith("FAILED")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
