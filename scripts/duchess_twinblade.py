"""Duchess Deep of Night loadout search: twinblade melee + Restage.

Usage: uv run scripts/duchess_twinblade.py [--top N] [--vessel NAME] [--max-curses N]
       [--need-str] [--twinblade SHARE]

Scoring and search run on the shared engine (scripts/scoring); this build's tables
and rules are in scripts/configs/duchess_twinblade.py. `--help` lists every flag; `--json PATH`
writes a build file (scripts/buildfile.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from scoring.cli import run  # noqa: E402

if __name__ == "__main__":
    run("duchess_twinblade")
