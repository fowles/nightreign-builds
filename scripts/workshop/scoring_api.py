"""Live scoring for the workshop, on the shared engine (scripts/scoring)."""
import json
import threading

import scoring
from scoring.cli import scorer_from_run

from . import data

SIDES = ("normal", "deep")
KIND = {"normal": "standard", "deep": "deep"}

_lock = threading.Lock()
_builds = {}  # canonical scorer JSON -> Build
_relics = {"src": None, "map": None}


class ScoreError(ValueError):
    """A request the scorer can't handle (bad scorer or loadout)."""


def build_for(scorer):
    """A cached Build for a {"config", "params"} scorer."""
    if not isinstance(scorer, dict) or scorer.get("config") not in scoring.CONFIGS:
        raise ScoreError(f"unknown scorer {scorer!r}")
    params = scorer.get("params") or {}
    if not isinstance(params, dict):
        raise ScoreError("scorer params must be an object")
    key = json.dumps({"config": scorer["config"], "params": params}, sort_keys=True)
    with _lock:
        b = _builds.get(key)
        if b is None:
            try:
                b = _builds[key] = scoring.get(scorer["config"], **params)
            except (TypeError, ValueError) as e:
                raise ScoreError(str(e)) from e
    return b


def relic_map():
    relics = scoring.load_relics()
    if _relics["src"] is not relics:
        _relics["src"], _relics["map"] = relics, {r.id: r for r in relics}
    return _relics["map"]


def _slots(loadout):
    """[(side, slot color, relic id)] for the six slots, nulls included."""
    out = []
    for side in SIDES:
        colors = loadout.get(f"{side}_colors") or "WWW"
        ids = loadout.get(side) or [None] * 3
        if not isinstance(ids, list) or len(ids) != 3:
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
    parts = build.breakdown(relics, report)
    return {
        **{k: round(v, 4) for k, v in parts.items()},
        "total": round(sum(parts.values()), 4),
        "report": report,
        "rally": build.has_rally(relics),
        "broken": build.broken(relics),
        "unknown": unknown,
        "misfit": misfit,
        "duplicates": dup,
    }


def candidates(scorer, loadout, slot, ids):
    """Total-score change from putting each id into `slot` ({side, i}).

    Mirrors the editor: a relic already on the same side swaps places with the slot's relic.
    """
    build = build_for(scorer)
    by_id = relic_map()
    side, i = slot.get("side"), slot.get("i")
    if side not in SIDES or i not in (0, 1, 2):
        raise ScoreError("slot must be {side: normal|deep, i: 0..2}")
    current = {s: list(loadout.get(s) or [None] * 3) for s in SIDES}

    def total(state):
        return build.score([by_id[x] for s in SIDES for x in state[s] if x and x in by_id])

    base = total(current)
    deltas = {}
    for rid in ids[:2000]:
        if rid not in by_id:
            continue
        state = {s: list(v) for s, v in current.items()}
        row = state[side]
        if rid in row and row.index(rid) != i:
            row[row.index(rid)] = row[i]
        row[i] = rid
        deltas[rid] = round(total(state) - base, 4)
    return {"base": round(base, 4), "deltas": deltas}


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
