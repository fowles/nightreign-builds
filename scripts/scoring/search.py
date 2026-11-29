"""Split six-slot loadout search (`--algo split`): shortlist relics per slot, score triples
per side, cross them. The default search is scoring/local.py, a joint local search over
all six slots; this one is kept for comparison, and for `seat` and SearchOpts.

Ordering is deterministic: relics keep DB order among equal ranks and triples
keep generation order among equal scores (stable sorts), so the same input
always gives the same result.
"""
import heapq
import itertools
from dataclasses import dataclass, field
from typing import Callable

from .engine import DISQUALIFY


@dataclass
class SearchOpts:
    per_slot: int = 80  # shortlist size per slot, by rank; 0 = every relic
    keep: int = 2000  # triples kept per side, split evenly across buckets
    max_curses: int = 99
    curse_scope: str = "all"  # "all": cap the six-relic total; "deep": cap the deep triple only
    fixed_normal: list | None = None  # normal side fixed (already seated in slot order)
    lock: tuple = ()  # relics that must be in their side's triple
    always: Callable | None = None  # relic -> bool: shortlisted even beyond per_slot
    extra: Callable | None = None  # relics past the per-slot cut (ranked) -> the ones to add too
    bucket: Callable | None = None  # triple -> key; default: carries rally (2 buckets)
    buckets: int = 2  # keep // buckets triples per bucket
    bucket_order: Callable | None = None  # groups dict -> key order (default: first seen)
    require_normal: tuple = ()  # predicates over the normal triple
    require_deep: tuple = ()
    require_all: tuple = ()  # predicates over all six relics
    context_normal: tuple = ()  # relics scored alongside each normal triple when ranking triples
    context_deep: tuple = ()  # same for deep triples (e.g. a relic locked on the normal side)
    rank: Callable | None = None  # relic -> shortlist rank; default build.solo
    exclude: frozenset = field(default_factory=frozenset)  # relic ids never used
    results: int = 100  # loadouts returned
    # Extra per-side selections on top of the buckets: (key, n) keeps the n triples with
    # the highest (key(triple), score). Selections may overlap; the cross skips repeats.
    also: tuple = ()
    # Predicates that rank first: each one a relic or triple meets adds PREFER to its
    # shortlist rank and triple rank (not to the reported score), so qualifying
    # relics survive the per-slot and per-side cuts.
    prefer: tuple = ()
    # Local search only (scoring/local.py): functions over all six relics giving how far a
    # count requirement is from being met (0 = met), so the climb can see progress toward it.
    shortfall: tuple = ()


PREFER = 100.0


def curse_count(relics):
    return sum(len(r.curses) for r in relics)


def seat(relics, colors):
    """Put `relics` in slots of `colors` (exact colors first, then White), or None if they don't fit."""
    for perm in itertools.permutations(relics):
        if all(r.fits(c) for r, c in zip(perm, colors)):
            return list(perm)
    return None


def _rank(build, opts):
    rank = opts.rank or build.solo
    if not opts.prefer:
        return rank
    return lambda r: rank(r) + PREFER * sum(p([r]) for p in opts.prefer)


def _shortlists(build, pool, colors, opts):
    rank = _rank(build, opts)
    lists = []
    for c in colors:
        fit = sorted((r for r in pool if r.fits(c)), key=lambda r: -rank(r))
        short = fit[: opts.per_slot] if opts.per_slot else fit
        if opts.per_slot and (opts.always or opts.extra):
            rest = fit[opts.per_slot:]
            add = [r for r in rest if opts.always(r)] if opts.always else []
            if opts.extra:
                add += opts.extra(rest)
            ids = {r.id for r in short}
            for r in add:
                if r.id not in ids:
                    short.append(r)
                    ids.add(r.id)
        lists.append(short)
    return lists


def _combos(lists, colors, locks):
    """Slot-ordered triples from shortlists; with locks, every triple holds each locked relic.

    With locks, `lists` are shortlisted from the pool without the locked relics.
    """
    if not locks:
        yield from itertools.product(*lists)
        return
    free = lists
    for slots in itertools.permutations(range(len(colors)), len(locks)):
        if not all(lock.fits(colors[i]) for lock, i in zip(locks, slots)):
            continue
        trial = list(free)
        for lock, i in zip(locks, slots):
            trial[i] = [lock]
        yield from itertools.product(*trial)


class _Best:
    """The best `per` items per bucket, ties broken by generation order (stable)."""

    def __init__(self, per):
        self.per = per
        self.heaps = {}
        self.seq = 0

    def add(self, key, score, item):
        self.seq += 1
        h = self.heaps.setdefault(key, [])
        entry = (score, -self.seq, item)
        if len(h) < self.per:
            heapq.heappush(h, entry)
        elif entry[:2] > h[0][:2]:
            heapq.heapreplace(h, entry)

    def ranked(self, key):
        # Best score first; equal scores in generation order (-seq descending).
        return [(s, item) for s, _, item in sorted(self.heaps.get(key, []), key=lambda e: e[:2], reverse=True)]

    def keys_by_best(self):
        return sorted(self.heaps, key=lambda k: max(e[:2] for e in self.heaps[k]), reverse=True)


def top_triples(build, pool, colors, opts, side_reqs, cap, context=()):
    """Best triples for one side's slot colors, split evenly across buckets.

    The default bucket is "carries rally": a side-only score credits rally fully
    even when the other side has a better copy, so one list would fill with rally
    triples and drop strong rally-less ones. `context` relics are scored with each
    triple (e.g. a fixed normal side when searching the deep side).
    """
    pool = [r for r in pool if len(r.curses) <= cap]
    pool_ids = {r.id for r in pool}
    locks = [r for r in opts.lock if r.id in pool_ids]
    lock_ids = {r.id for r in locks}
    lists = _shortlists(build, [r for r in pool if r.id not in lock_ids], colors, opts)
    context = list(context)
    # Same-color slots draw from the same list: keep one order of each pair. A White
    # slot can hold any relic, so sets can repeat in other orders: track them.
    same = [(i, j) for i, j in itertools.combinations(range(3), 2) if colors[i] == colors[j]]
    seen = set() if "W" in colors else None
    default = opts.bucket is None
    best = _Best(opts.keep // 2 if default else opts.keep // opts.buckets)
    extra = [(key, _Best(n)) for key, n in opts.also]
    for combo in _combos(lists, colors, locks):
        a, b, c = combo
        if a.id == b.id or a.id == c.id or b.id == c.id:
            continue
        if any(combo[i].id >= combo[j].id for i, j in same):
            continue
        if seen is not None:
            ids = frozenset((a.id, b.id, c.id))
            if ids in seen:
                continue
            seen.add(ids)
        if len(a.curses) + len(b.curses) + len(c.curses) > cap:
            continue
        if side_reqs and not all(req(combo) for req in side_reqs):
            continue
        key = build.has_rally(combo) if default else opts.bucket(combo)
        s = build.score(list(combo) + context)
        if opts.prefer:
            s += PREFER * sum(p(combo) for p in opts.prefer)
        best.add(key, s, combo)
        for k, sel in extra:
            sel.add(0, (k(combo), s), combo)
    if default:
        keys = [k for k in (True, False) if k in best.heaps]
    elif opts.bucket_order:
        keys = opts.bucket_order(best.heaps)
    else:
        keys = best.keys_by_best()
    out = [t for k in keys for t in best.ranked(k)]
    for _, sel in extra:
        out += [(s, combo) for (_, s), combo in sel.ranked(0)]
    return out


def search(build, relics, normal, deep, opts=None):
    """Ranked (total, normal triple, deep triple) for one vessel, best first (top `opts.results`)."""
    opts = opts or SearchOpts()
    rank = _rank(build, opts)
    usable = [r for r in relics if r.id not in opts.exclude and rank(r) > DISQUALIFY / 2]
    std = [r for r in usable if r.kind == "standard"]
    dp = [r for r in usable if r.kind == "deep"]
    if opts.fixed_normal is not None:
        fixed = tuple(opts.fixed_normal)
        nt = [(build.score(fixed), fixed)]
        dt = top_triples(build, dp, deep, opts, opts.require_deep, opts.max_curses, context=fixed)
    else:
        nt = top_triples(build, std, normal, opts, opts.require_normal, opts.max_curses, opts.context_normal)
        dt = top_triples(build, dp, deep, opts, opts.require_deep, opts.max_curses, opts.context_deep)
    best = _Best(opts.results)
    seen = set() if opts.also else None
    for _, n in nt:
        for _, d in dt:
            six = list(n) + list(d)
            if seen is not None:
                ids = frozenset(r.id for r in six)
                if ids in seen:
                    continue
                seen.add(ids)
            if opts.curse_scope == "all" and curse_count(six) > opts.max_curses:
                continue
            if opts.require_all and not all(req(six) for req in opts.require_all):
                continue
            best.add(0, build.score(six), (n, d))
    return [(s, n, d) for s, (n, d) in best.ranked(0)]
