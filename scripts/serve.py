"""Serve the build workshop: browse builds, swap relics, save loadouts.

Usage: python3 -I scripts/serve.py [--port 8765] [--host 127.0.0.1]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from workshop.server import serve  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8765)
    args = ap.parse_args()
    serve(args.host, args.port)


if __name__ == "__main__":
    main()
