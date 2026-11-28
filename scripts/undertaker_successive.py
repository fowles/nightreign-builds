"""Undertaker Deep of Night loadout search: successive-attack light chains, survivability first.

Usage: uv run scripts/undertaker_successive.py [--weapon hammer|dual|twinblade|curved|fist]
       [--top N] [--vessel NAME] [--max-curses N] [--no-necklace]

Scoring and search run on the shared engine (scripts/scoring); this build's tables
and rules are in scripts/configs/undertaker_successive.py. `--help` lists every flag; `--json PATH`
writes a build file (scripts/buildfile.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from scoring.cli import run  # noqa: E402

if __name__ == "__main__":
    run("undertaker_successive")
