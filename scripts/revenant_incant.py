"""Revenant Deep of Night loadout search: incantation caster, general and one-spell variants.

Usage: uv run scripts/revenant_incant.py --build {general,oflame,dragonfire,lightning,beast,holy}
       [--top N] [--vessel NAME] [--max-curses N] [--rally X] [--min-focus N]
       uv run scripts/revenant_incant.py --inventory

Scoring and search run on the shared engine (scripts/scoring); this build's tables
and rules are in scripts/configs/revenant_incant.py. `--help` lists every flag; `--json PATH`
writes a build file (scripts/buildfile.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from scoring.cli import run  # noqa: E402

if __name__ == "__main__":
    run("revenant_incant")
