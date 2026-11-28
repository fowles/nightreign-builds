"""Damage: total = Σ slice share × Π(1 + buff) over buffs that cover the slice.

A buff covers a slice when its scope is "all" or one of the slice's tags.
The coverage model in CLAUDE.md ("Coverage") is the special case of one slice
per narrow scope plus a remainder slice with no tags.
"""
from .model import POINTS_PER_PCT


def coverage_slices(coverage):
    """Slices for a coverage dict {scope: share}, "all" excluded."""
    sub = [sc for sc in coverage if sc != "all"]
    rest = 1 - sum(coverage[sc] for sc in sub)
    return [(rest, frozenset())] + [(coverage[sc], frozenset({sc})) for sc in sub]


def damage_points(buffs, slices):
    """Points for damage Pct buffs over tagged slices."""
    mult = {}
    for b in buffs:
        mult[b.scope] = mult.get(b.scope, 1.0) * (1 + b.size / 100)
    total = 0.0
    for share, tags in slices:
        m = 1.0
        for scope in tags:
            m *= mult.get(scope, 1.0)
        total += share * m
    return POINTS_PER_PCT * (mult.get("all", 1.0) * total - 1) * 100
