"""Shared scoring engine for relic loadouts.

    import scoring
    build = scoring.get("ironeye", build="isa")
    build.breakdown(relics)  # {"damage", "sustain", "utility", "penalties"}

Configs live in scripts/configs/<name>.py, each defining a `Config` subclass of
scoring.engine.Build.
"""
import importlib
import sys
from pathlib import Path

from .engine import DISQUALIFY, Build, Ctx  # noqa: F401
from .model import POINTS_PER_PCT, RALLY, Pct, family  # noqa: F401
from .relics import Relic, load_relics  # noqa: F401

_SCRIPTS = Path(__file__).resolve().parent.parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

CONFIGS = sorted(p.stem for p in (_SCRIPTS / "configs").glob("*.py") if p.stem != "__init__")


def config_class(name):
    if name not in CONFIGS:
        raise KeyError(f"unknown scoring config {name!r}; known: {', '.join(CONFIGS)}")
    cls = importlib.import_module(f"configs.{name}").Config
    cls.name = name
    return cls


def get(name, **params):
    """A fresh Build for config `name` with `params` (defaults for the rest)."""
    return config_class(name)(**params)
