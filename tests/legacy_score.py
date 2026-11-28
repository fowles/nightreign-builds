"""Score loadouts with a legacy scoring script, set up the way its main() does.

Usage: uv run tests/legacy_score.py <script> [script args...] < {"loadouts": [[id, ...], ...]}
Prints a JSON list of {damage, sustain, utility, penalties} per loadout.

Each run is its own process because the legacy scripts patch shared module
globals (raider_charged is monkeypatched by four other scripts). Delete this
file once every legacy engine is retired (plan Task 7).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))


def parse(mod, argv):
    """Parse argv with the legacy script's own parser, without running main()."""
    captured = {}

    class Stop(Exception):
        pass

    real = argparse.ArgumentParser.parse_args

    def grab(self, args=None, namespace=None):
        captured["args"] = real(self, argv, namespace)
        raise Stop

    argparse.ArgumentParser.parse_args = grab
    try:
        mod.main()
    except Stop:
        pass
    finally:
        argparse.ArgumentParser.parse_args = real
    return captured["args"]


def setup_raider_charged(argv):
    import raider_charged as rc
    parse(rc, argv)
    relics = rc.load()
    return relics, rc.breakdown


SETUP = {
    "raider_charged": setup_raider_charged,
}


def main():
    script, argv = sys.argv[1], sys.argv[2:]
    relics, breakdown = SETUP[script](argv)
    by_id = {r.id: r for r in relics}
    req = json.load(sys.stdin)
    out = []
    for ids in req["loadouts"]:
        parts = breakdown([by_id[i] for i in ids])
        out.append({k: float(v) for k, v in parts.items()})
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
