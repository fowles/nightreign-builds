"""Build: one build's tables plus the shared scoring pipeline.

A config subclasses Build, sets its tables as class attributes, builds its
effect weights in make_categories(), and overrides hooks only where the build
needs logic that tables can't express. Instances never share mutable state,
so any number of builds (and variants) can score side by side.
"""
from collections import Counter

from .damage import coverage_slices, damage_points
from .model import CATEGORIES, POINTS_PER_PCT, RALLY, Pct
from .sustain import sustain_points

DISQUALIFY = -1000


class Ctx:
    """The loadout-level state hooks read and adjust during breakdown()."""

    def __init__(self, relics, report):
        self.relics = relics
        self.report = report
        self.parts = dict.fromkeys(CATEGORIES, 0.0)
        self.pcts = []  # multiplicative effects (Pct), combined after hooks
        self.tiers = {}  # family -> best tier on the loadout (every non-Dormant family)
        self.best = {}  # (family, category) -> best non-stacking positive value
        self.curses = Counter()
        self.dormant = []
        self.starts = []  # starting-armament affinities
        self.slices = None
        self.bars_extra = 0.0  # max-HP bars per fight added (or lost) in the penalty eHP product
        self.maxhp_curse = []  # extra max-HP percentages from curses, applied in the penalty product


class Build:
    name = None  # config name, set by the registry
    nightfarer = None
    PARAMS = {}  # param name -> default

    # Fight model (CLAUDE.md). All guesses.
    coverage = {"all": 1.0}
    incoming = {"physical": 0.6, "fire": 0.1, "holy": 0.1, "lightning": 0.1, "magic": 0.1}
    affinity = ("fire", "holy", "lightning", "magic")
    fight_hp_budget = 3.0
    ally_factor = 0.5
    allies = 2

    stacking = frozenset()
    prefix_weights = ()  # (prefix, weight, category) for effects not in the tables
    dormant_ok = {}
    dormant_bad = -8
    dormant_extra = -3  # per Dormant Power beyond the first
    curse_penalty = {}
    curse_default = -2
    dup_curse = -1  # extra per repeat of the same curse
    dup_curse_exempt = frozenset()
    curse_maxhp = {}  # curse -> max-HP % applied inside the eHP product
    unverified_penalty = -0.5
    vessels = {}  # name -> (normal colors, deep colors); "W" = any
    rally = RALLY

    def __init__(self, **params):
        unknown = set(params) - set(self.PARAMS)
        if unknown:
            raise TypeError(f"{self.name}: unknown params {sorted(unknown)}")
        self.params = {**self.PARAMS, **params}
        self.configure()
        self.categories = self.make_categories()
        self.table = {}  # family -> [(category, tier weights)]
        for cat, fams in self.categories.items():
            for fam, w in fams.items():
                self.table.setdefault(fam, []).append((cat, w))
        self._solo = {}

    # ---------------------------------------------------------- config surface

    def configure(self):
        """Set per-variant tables from self.params (before make_categories)."""

    def make_categories(self):
        """category -> family -> tier weights (index 0 = base, 1 = "+1", ...)."""
        return {}

    def scorer(self):
        return {"config": self.name, "params": dict(self.params)}

    def requirements(self):
        """name -> predicate over a six-relic loadout; search filters on them, the server reports them."""
        return {}

    def broken(self, relics):
        return [name for name, ok in self.requirements().items() if not ok(relics)]

    # ---------------------------------------------------------- effect constructors

    def rank_damage(self, size, scope):
        """Single-effect ranking weight of a damage buff (not used for scoring)."""
        return POINTS_PER_PCT * size * self.coverage[scope]

    def pct(self, sizes, scope="all"):
        """Tier weights for a damage buff of `sizes` percent over `scope`."""
        return [Pct(self.rank_damage(s, scope), "damage", scope, s) for s in sizes]

    def ehp(self, sizes):
        """Tier weights for a self max-HP-like gain: multiplies self eHP by (1 + `sizes` percent)."""
        return [Pct(POINTS_PER_PCT * s, "maxhp", "self", s) for s in sizes]

    def negation(self, sizes, scope):
        """Tier weights for `sizes` percent damage negation ("affinity" = every element, "all" = everything)."""
        if scope == "all":
            share = sum(self.incoming.values())
        elif scope == "affinity":
            share = sum(self.incoming[t] for t in self.affinity)
        else:
            share = self.incoming[scope]
        return [Pct(POINTS_PER_PCT * share * (100 / (100 - s) - 1) * 100, "negation", scope, s) for s in sizes]

    def heal(self, per_fight):
        """Tier weights for self-healing worth `per_fight` max-HP bars over the reference fight."""
        return [Pct(POINTS_PER_PCT * h / self.fight_hp_budget * 100, "heal", "self", h) for h in per_fight]

    def team(self, sizes):
        """Tier weights for an eHP gain of `sizes` percent for each ally (added, not multiplied)."""
        return [POINTS_PER_PCT * s * self.ally_factor * self.allies for s in sizes]

    # ---------------------------------------------------------- weights

    def weights(self, fam, tier, text):
        """[(category, value)] for one effect."""
        if fam in self.table:
            return [(cat, w[min(tier, len(w) - 1)]) for cat, w in self.table[fam]]
        for prefix, w, cat in self.prefix_weights:
            if text.startswith(prefix):
                return [(cat, w)]
        return []

    # ---------------------------------------------------------- hooks

    def base_slices(self, ctx):
        return coverage_slices(self.coverage)

    def hook_effects(self, ctx):
        """Add loadout-level effects: Pcts, flat points, slices, bars lost, report entries."""

    def curse_penalty_for(self, curse, n, ctx):
        pen = self.curse_penalty.get(curse, self.curse_default) * n
        if curse not in self.dup_curse_exempt:
            pen += self.dup_curse * (n - 1)
        return pen

    def dormant_penalty(self, dormant):
        pen = sum(self.dormant_ok.get(d, self.dormant_bad) for d in dormant)
        return pen + self.dormant_extra * max(0, len(dormant) - 1)

    def sustain(self, effects, maxhp_extra=(), bars_extra=0.0):
        return sustain_points(effects, self.incoming, self.affinity, self.fight_hp_budget, maxhp_extra, bars_extra)

    # ---------------------------------------------------------- scoring

    def collect(self, relics, report=None):
        """Gather a loadout's effects into a Ctx (before hooks)."""
        ctx = Ctx(relics, report)
        parts = ctx.parts
        for r in relics:
            for fam, tier, text in r.parsed:
                ctx.tiers[fam] = max(ctx.tiers.get(fam, -1), tier)
                for cat, v in self.weights(fam, tier, text):
                    # Attack buffs and negative values (stat swaps) always apply; other positives take the max.
                    if fam in self.stacking or v < 0:
                        if isinstance(v, Pct):
                            ctx.pcts.append(v)
                        else:
                            parts[cat] += v
                    elif v > ctx.best.get((fam, cat), 0):
                        ctx.best[(fam, cat)] = v
            ctx.curses.update(r.curses)
            ctx.dormant += r.dormant
            ctx.starts += r.start
            parts["penalties"] += self.unverified_penalty * len(r.unverified)
        for (fam, cat), v in ctx.best.items():
            if isinstance(v, Pct):
                ctx.pcts.append(v)
            else:
                parts[cat] += v
        ctx.maxhp_curse = [self.curse_maxhp[c] for c, n in ctx.curses.items() if c in self.curse_maxhp for _ in range(n)]
        ctx.slices = self.base_slices(ctx)
        return ctx

    def breakdown(self, relics, report=None):
        """Score split into damage / sustain / utility / penalties; values sum to the total."""
        ctx = self.collect(relics, report)
        self.hook_effects(ctx)
        parts = ctx.parts
        parts["damage"] += damage_points([p for p in ctx.pcts if p.kind == "damage"], ctx.slices)
        selfs = [p for p in ctx.pcts if p.kind in ("maxhp", "heal", "negation")]
        clean = self.sustain(selfs)
        parts["sustain"] += clean
        parts["penalties"] += self.sustain(selfs, ctx.maxhp_curse, ctx.bars_extra) - clean
        for c, n in ctx.curses.items():
            parts["penalties"] += self.curse_penalty_for(c, n, ctx)
        parts["penalties"] += self.dormant_penalty(ctx.dormant)
        return parts

    def score(self, relics):
        return sum(self.breakdown(relics).values())

    def solo(self, relic):
        """A relic's score on its own: the shortlist ranking for search."""
        s = self._solo.get(relic.id)
        if s is None:
            s = self._solo[relic.id] = self.score([relic])
        return s

    def has_rally(self, relics):
        return any(r.has(self.rally) for r in relics)
