"""Guardian Deep of Night loadout search: guard and poke, stacking Improved Initial Standard Attack (ISA).

Usage: uv run scripts/guardian_poke.py [--top N] [--min-isa N] [--initial SHARE] [--base ID,ID,ID]
       [--max-curses N]

Scoring and search run on the shared engine (scripts/scoring); this build's tables
and rules are in scripts/configs/guardian_poke.py. `--help` lists every flag; `--json PATH`
writes a build file (scripts/buildfile.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from scoring.cli import run  # noqa: E402

if __name__ == "__main__":
    run("guardian_poke")
