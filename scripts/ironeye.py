"""Ironeye Deep of Night loadout search: poison mark, initial standard attack, and affinity builds.

Usage: uv run scripts/ironeye.py --build {poison,isa,affinity} [--switch-add PCT] [--top N]
       [--vessel NAME] [--max-curses N] [--min-isa N] [--no-art-poison]

Scoring and search run on the shared engine (scripts/scoring); this build's tables
and rules are in scripts/configs/ironeye.py. `--help` lists every flag; `--json PATH`
writes a build file (scripts/buildfile.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from scoring.cli import run  # noqa: E402

if __name__ == "__main__":
    run("ironeye")
