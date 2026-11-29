"""Live scoring for the workshop, on the shared engine (scripts/scoring)."""
import json
import threading

import scoring
from scoring.cli import scorer_from_run
from scoring.model import DEFENSE_STACKING, RALLY_PAIR

from . import data

SIDES = ("normal", "deep")
KIND = {"normal": "standard", "deep": "deep"}

_lock = threading.Lock()
_builds = {}  # canonical scorer JSON -> Build
_relics = {"src": None, "map": None}


class ScoreError(ValueError):
    """A request the scorer can't handle (bad scorer or loadout)."""


def _check_params(cls, params):
    """Params must be known and of their default's type (an int may stand in for a float)."""
    for k, v in params.items():
        if k not in cls.PARAMS:
            raise ScoreError(f"{cls.name}: unknown param {k!r}")
        default = cls.PARAMS[k]
        if default is None or v is None:
            continue
        ok = isinstance(v, type(default)) and not (isinstance(v, bool) and not isinstance(default, bool))
        if isinstance(default, float) and isinstance(v, int) and not isinstance(v, bool):
            ok = True
        if not ok:
            raise ScoreError(f"{cls.name}: param {k!r} must be {type(default).__name__}, not {type(v).__name__}")


def build_for(scorer):
    """A cached Build for a {"config", "params"} scorer."""
    if not isinstance(scorer, dict) or scorer.get("config") not in scoring.CONFIGS:
        raise ScoreError(f"unknown scorer {scorer!r}")
    params = scorer.get("params") or {}
    if not isinstance(params, dict):
        raise ScoreError("scorer params must be an object")
    relic_map()  # drops cached Builds if the relic DB changed
    key = json.dumps({"config": scorer["config"], "params": params}, sort_keys=True)
    with _lock:
        b = _builds.get(key)
        if b is None:
            cls = scoring.config_class(scorer["config"])
            _check_params(cls, params)
            try:
                b = _builds[key] = cls(**params)
            except (TypeError, ValueError, KeyError) as e:
                raise ScoreError(f"{scorer['config']}: bad params {params}: {e}") from e
    return b


def relic_map():
    """id -> Relic for the current DB. A changed DB drops every cached Build, whose
    per-relic caches are keyed by relic id (the scanner reuses ids)."""
    relics = scoring.load_relics()
    with _lock:
        if _relics["src"] is not relics:
            _builds.clear()
            _relics["map"] = {r.id: r for r in relics}
            _relics["src"] = relics
        return _relics["map"]


def _slots(loadout):
    """[(side, slot color, relic id)] for the six slots, nulls included."""
    if not isinstance(loadout, dict):
        raise ScoreError("loadout must be an object")
    out = []
    for side in SIDES:
        colors = loadout.get(f"{side}_colors", "WWW")
        if not isinstance(colors, str) or len(colors) != 3 or not set(colors) <= set("RGBYW"):
            raise ScoreError(f"{side}_colors must be three of RGBYW")
        ids = loadout.get(side, [None] * 3)
        if not isinstance(ids, list) or len(ids) != 3 or not all(i is None or isinstance(i, str) for i in ids):
            raise ScoreError(f"{side} must list three relic ids (null for empty)")
        out += [(side, c, i) for c, i in zip(colors, ids)]
    return out


def score(scorer, loadout):
    """Score split, report, and loadout checks for one loadout."""
    build = build_for(scorer)
    by_id = relic_map()
    slots = _slots(loadout)
    relics, unknown, misfit, seen, dup = [], [], [], set(), []
    for side, color, rid in slots:
        if not rid:
            continue
        r = by_id.get(rid)
        if r is None:
            unknown.append(rid)
            continue
        relics.append(r)
        if r.kind != KIND[side] or not r.fits(color):
            misfit.append(rid)
        if rid in seen and rid not in dup:
            dup.append(rid)
        seen.add(rid)
    report = {}
    try:
        parts = build.breakdown(relics, report)
        broken = build.broken(relics)
    except (TypeError, ValueError, KeyError) as e:
        raise ScoreError(f"{build.name} couldn't score this loadout: {e}") from e
    return {
        **{k: round(v, 4) for k, v in parts.items()},
        "total": round(sum(parts.values()), 4),
        "report": report,
        "rally": build.has_rally(relics),
        # Families whose copies all count (the workshop hides "also on" for them),
        # and the Rally tiers that stack with each other.
        "stacking": sorted(build.stacking | DEFENSE_STACKING),
        "rally_pair": list(RALLY_PAIR),
        "broken": broken,
        "unknown": unknown,
        "misfit": misfit,
        "duplicates": dup,
    }


def candidates(scorer, loadout, slot, ids):
    """Score change from putting each id into `slot` ({side, i}): the total and each part.

    Returns {"base": {total, damage, ...}, "deltas": {id: {total, damage, ...}}}.
    Mirrors the editor: a relic already on the same side swaps places with the slot's relic.
    """
    build = build_for(scorer)
    by_id = relic_map()
    _slots(loadout)
    if not isinstance(slot, dict) or slot.get("side") not in SIDES or slot.get("i") not in (0, 1, 2):
        raise ScoreError("slot must be {side: normal|deep, i: 0..2}")
    if not isinstance(ids, list) or not all(isinstance(x, str) for x in ids):
        raise ScoreError("ids must be a list of relic ids")
    side, i = slot["side"], slot["i"]
    current = {s: list(loadout.get(s, [None] * 3)) for s in SIDES}

    def parts(state):
        p = build.breakdown([by_id[x] for s in SIDES for x in state[s] if x and x in by_id])
        return {**p, "total": sum(p.values())}

    base = parts(current)
    deltas = {}
    for rid in ids[:2000]:
        if rid not in by_id:
            continue
        state = {s: list(v) for s, v in current.items()}
        row = state[side]
        if rid in row and row.index(rid) != i:
            row[row.index(rid)] = row[i]
        row[i] = rid
        got = parts(state)
        deltas[rid] = {k: round(got[k] - base[k], 4) for k in got}
    return {"base": {k: round(v, 4) for k, v in base.items()}, "deltas": deltas}


def loadout_scorer(build_file, loadout):
    """The scorer for one loadout of a build file, or None if it can't be derived."""
    if build_file.get("source") == "saved":
        return build_file.get("scorer")
    run = next((r for r in build_file.get("runs", []) if r.get("variant") == loadout.get("variant")), None)
    if run is None:
        return None
    try:
        return scorer_from_run(run)
    except KeyError:
        return None


def scorers(nightfarer=None):
    """Distinct scorers used by build files, labeled "<build> · <variant>"."""
    out, seen = [], set()
    for b in data.list_builds():
        if nightfarer and b.get("nightfarer") != nightfarer:
            continue
        for lo in b.get("loadouts", []):
            sc = lo.get("scorer")
            if not sc:
                continue
            key = json.dumps(sc, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            label = b["name"] + (f" · {lo['variant']}" if lo.get("variant") and lo["variant"] != "default" else "")
            out.append({"label": label, "scorer": sc, "nightfarer": b.get("nightfarer")})
    return out
