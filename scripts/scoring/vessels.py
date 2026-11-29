"""Vessel slot colors from reference/vessels.json (written by scripts/build_vessels.py)."""
import json
from functools import cache
from pathlib import Path

VESSELS = Path(__file__).resolve().parents[2] / "reference" / "vessels.json"


@cache
def _all():
    return tuple(json.loads(VESSELS.read_text())["vessels"])


def load_vessels(nightfarer):
    """{name: (normal colors, deep colors)} for one Nightfarer's vessels plus the grails.

    Colors are one letter per slot (R/G/B/Y, W = any), in slot order.
    """
    out = {v["name"]: (v["normal"], v["deep"]) for v in _all()
           if v["nightfarer"] in (nightfarer, None)}
    if len(out) == sum(v["nightfarer"] is None for v in _all()):
        raise KeyError(f"no vessels for Nightfarer {nightfarer!r}")
    return out
