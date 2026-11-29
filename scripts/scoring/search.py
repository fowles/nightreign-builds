"""Six-slot loadout search: a joint local search over whole loadouts, scored exactly.

1. Seeds: greedy fills (each slot takes the relic that most raises the
   loadout's objective), one from empty and one started from each of the best
   few relics, so the runs begin in different places.
2. Climb: repeatedly take the best single-relic swap over every relic that
   fits any slot (no shortlist); when none improves, try every two-slot swap
   over each slot's best `pair_width` replacements by marginal gain, either
   side. Stop at a loadout no such move improves.
3. Perturb: from each local optimum, replace `kick` slots with random
   good-marginal relics and climb again (`kicks` times, fixed RNG seed).

Requirements and the curse cap aren't filters during the climb: each broken
one costs INFEASIBLE in the objective, so the climb can pass through
infeasible loadouts. A count requirement (N copies of something) should also
give its distance via SearchOpts.shortfall, or the climb can't see progress
toward it. Only feasible loadouts are returned, and every feasible loadout
scored along the way competes for the top `results`, so runners-up are exact
six-relic scores too. Not proven optimal.

Deterministic: candidates keep DB order among ties and the RNG is seeded.
"""
import heapq
import itertools
import random
from dataclasses import dataclass, field
from typing import Callable

from .engine import DISQUALIFY

PREFER = 100.0
INFEASIBLE = 1000.0


@dataclass
class SearchOpts:
    max_curses: int = 99
    curse_scope: str = "all"  # "all": cap the six-relic total; "deep": cap the deep triple only
    fixed_normal: list | None = None  # normal side fixed (already seated in slot order)
    lock: tuple = ()  # relics that must be in the loadout
    require_normal: tuple = ()  # predicates over the normal triple
    require_deep: tuple = ()
    require_all: tuple = ()  # predicates over all six relics
    # Functions over the relics placed so far giving how far a count requirement is from
    # being met (0 = met), so the climb can see progress toward it.
    shortfall: tuple = ()
    rank: Callable | None = None  # relic -> rank, for the DISQUALIFY filter and seed order; default build.solo
    exclude: frozenset = field(default_factory=frozenset)  # relic ids never used
    results: int = 100  # loadouts returned
    # Predicates over the loadout that rank first: each one met adds PREFER to the
    # objective (not to the reported score).
    prefer: tuple = ()


def seat(relics, colors):
    """Put `relics` in slots of `colors` (exact colors first, then White), or None if they don't fit."""
    for perm in itertools.permutations(relics):
        if all(r.fits(c) for r, c in zip(perm, colors)):
            return list(perm)
    return None


class _Top:
    """Best `n` distinct feasible loadouts by score, ties in the order found."""

    def __init__(self, n):
        self.n = n
        self.heap = []  # (score, -seq, key, slots)
        self.keys = set()
        self.seq = 0

    def add(self, score, key, slots):
        if key in self.keys:
            return
        self.seq += 1
        entry = (score, -self.seq, key, slots)
        if len(self.heap) < self.n:
            heapq.heappush(self.heap, entry)
            self.keys.add(key)
        elif entry[:2] > self.heap[0][:2]:
            old = heapq.heapreplace(self.heap, entry)
            self.keys.discard(old[2])
            self.keys.add(key)

    def ranked(self):
        return sorted(self.heap, key=lambda e: e[:2], reverse=True)


class _Search:
    def __init__(self, build, relics, normal, deep, opts, seeds, pair_width, kicks, kick):
        self.build, self.opts = build, opts
        self.colors = list(normal) + list(deep)
        self.seeds, self.pair_width, self.kicks, self.kick = seeds, pair_width, kicks, kick
        rank = opts.rank or build.solo
        usable = [r for r in relics if r.id not in opts.exclude and rank(r) > DISQUALIFY / 2]
        self.rank = {r.id: rank(r) for r in usable}
        # Candidates per slot, in DB order.
        self.cands = []
        for i, c in enumerate(self.colors):
            kind = "standard" if i < 3 else "deep"
            self.cands.append([r for r in usable if r.kind == kind and r.fits(c)])
        self.frozen = set()
        self.fixed = {}
        if opts.fixed_normal is not None:
            for i, r in enumerate(opts.fixed_normal):
                self.fixed[i] = r
                self.frozen.add(i)
        self.cache = {}
        self.top = _Top(opts.results)

    # ------------------------------------------------------------ objective

    def evaluate(self, slots):
        """Objective for a full or partial loadout (None = empty slot); records feasible full ones."""
        rs = [r for r in slots if r is not None]
        key = frozenset(r.id for r in rs)
        hit = self.cache.get(key)
        if hit is not None:
            return hit
        b, o = self.build, self.opts
        score = b.score(rs)
        bad = 0
        if len(rs) == 6:
            normal, deep = slots[:3], slots[3:]
            curses = sum(len(r.curses) for r in (deep if o.curse_scope == "deep" else rs))
            bad += max(0, curses - o.max_curses)
            bad += sum(not req(normal) for req in o.require_normal)
            bad += sum(not req(deep) for req in o.require_deep)
            bad += sum(not req(rs) for req in o.require_all)
            if not bad:
                self.top.add(score, key, (tuple(normal), tuple(deep)))
        bad += sum(f(rs) for f in o.shortfall)
        obj = score - INFEASIBLE * bad + PREFER * sum(p(rs) for p in o.prefer)
        self.cache[key] = obj
        return obj

    # ------------------------------------------------------------ moves

    def options(self, slots, i):
        """(objective, relic) for every relic that can go in slot i, best first."""
        used = {r.id for j, r in enumerate(slots) if r is not None and j != i}
        out = []
        trial = list(slots)
        for r in self.cands[i]:
            if r.id in used:
                continue
            trial[i] = r
            out.append((self.evaluate(trial), r))
        out.sort(key=lambda t: -t[0])  # stable: DB order among ties
        return out

    def free(self):
        return [i for i in range(6) if i not in self.frozen]

    def climb(self, slots):
        cur = self.evaluate(slots)
        while True:
            best, move = cur, None
            opts = {}
            for i in self.free():
                opts[i] = self.options(slots, i)
                if opts[i] and opts[i][0][0] > best + 1e-9:
                    best, move = opts[i][0][0], ((i, opts[i][0][1]),)
            if move is None:
                move, best = self.pair_move(slots, opts, cur)
            if move is None:
                return slots, cur
            for i, r in move:
                slots[i] = r
            cur = best

    def pair_move(self, slots, opts, cur):
        best, move = cur, None
        free = self.free()
        w = self.pair_width
        for x, i in enumerate(free):
            for j in free[x + 1:]:
                for _, a in opts[i][:w]:
                    for _, b in opts[j][:w]:
                        if a.id == b.id or a.id == slots[j].id or b.id == slots[i].id:
                            continue
                        trial = list(slots)
                        trial[i], trial[j] = a, b
                        v = self.evaluate(trial)
                        if v > best + 1e-9:
                            best, move = v, ((i, a), (j, b))
        return move, best

    # ------------------------------------------------------------ seeds

    def greedy(self, slots):
        """Fill empty slots one at a time, each with the relic that most raises the objective."""
        slots = list(slots)
        while None in slots:
            best = None
            for i in range(6):
                if slots[i] is not None:
                    continue
                o = self.options(slots, i)
                if o and (best is None or o[0][0] > best[0]):
                    best = (o[0][0], i, o[0][1])
            if best is None:
                return None
            slots[best[1]] = best[2]
        return slots

    def starts(self):
        """Empty loadouts with fixed and locked relics seated, one per lock placement."""
        bases = [[self.fixed.get(i) for i in range(6)]]
        for lock in self.opts.lock:
            nxt = []
            for b in bases:
                seen = set()
                for i in range(6):
                    side = "standard" if i < 3 else "deep"
                    if b[i] is not None or lock.kind != side or not lock.fits(self.colors[i]):
                        continue
                    if (side, self.colors[i]) in seen:
                        continue
                    seen.add((side, self.colors[i]))
                    t = list(b)
                    t[i] = lock
                    nxt.append(t)
            bases = nxt
        return bases

    def run(self):
        rng = random.Random(0)
        lock_ids = {r.id for r in self.opts.lock}
        for base in self.starts():
            locked = {i for i, r in enumerate(base) if r is not None and r.id in lock_ids}
            self.frozen |= locked
            # Seeds: plain greedy, then greedy after forcing each of the best relics into its slot.
            seeds = [base]
            firsts = []
            for i in (i for i in range(6) if base[i] is None):
                firsts += [(self.rank[r.id], i, r) for r in self.cands[i]]
            firsts.sort(key=lambda t: -t[0])
            seen = set()
            for _, i, r in firsts:
                if len(seeds) >= self.seeds:
                    break
                if r.id in seen:
                    continue
                seen.add(r.id)
                t = list(base)
                t[i] = r
                seeds.append(t)
            for seed in seeds:
                slots = self.greedy(seed)
                if slots is None:
                    continue
                slots, cur = self.climb(slots)
                for _ in range(self.kicks):
                    trial = list(slots)
                    free = self.free()
                    for i in rng.sample(free, min(self.kick, len(free))):
                        o = self.options(trial, i)[: max(self.pair_width, 1) * 2]
                        if o:
                            trial[i] = rng.choice(o)[1]
                    trial, v = self.climb(trial)
                    if v > cur + 1e-9:
                        slots, cur = trial, v
            self.frozen -= locked
        return [(s, n, d) for s, _, _, (n, d) in self.top.ranked()]


def search(build, relics, normal, deep, opts=None, seeds=16, pair_width=12, kicks=4, kick=3):
    """Ranked (total, normal triple, deep triple) for one vessel, best first (top `opts.results`)."""
    return _Search(build, relics, normal, deep, opts or SearchOpts(), seeds, pair_width, kicks, kick).run()
