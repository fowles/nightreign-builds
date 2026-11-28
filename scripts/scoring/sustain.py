"""Self-sustain as one effective-HP product (CLAUDE.md "Fight model")."""
from .model import POINTS_PER_PCT


def sustain_points(effects, incoming, affinity, budget, maxhp_extra=(), bars_extra=0.0):
    """Points for self-sustain Pct effects.

    eHP = (1 + max HP) × (1 + heals / budget) / damage taken. Max HP multiplies,
    heals add (in max-HP bars per fight), negations multiply per damage type;
    "affinity" negation covers every element and "all" every type.
    `maxhp_extra` are extra max-HP percentages (e.g. from curses); `bars_extra`
    adds max-HP bars per fight (negative for HP lost to procs).
    """
    keep = {}
    maxhp = 1.0
    bars = bars_extra
    for e in effects:
        if e.kind == "negation":
            keep[e.scope] = keep.get(e.scope, 1.0) * (1 - e.size / 100)
        elif e.kind == "maxhp":
            maxhp *= 1 + e.size / 100
        else:
            bars += e.size
    for m in maxhp_extra:
        maxhp *= 1 + m / 100
    aff = keep.get("affinity", 1.0)
    taken = incoming["physical"] * keep.get("physical", 1.0)
    taken += sum(incoming[t] * aff * keep.get(t, 1.0) for t in affinity)
    taken *= keep.get("all", 1.0) / sum(incoming.values())
    return POINTS_PER_PCT * (maxhp * (1 + bars / budget) / taken - 1) * 100
