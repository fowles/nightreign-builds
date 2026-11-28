"""Raider Deep of Night loadout search: The Night of Dregs (R00844).

Usage: uv run scripts/raider_dregs.py [--top N] [--vessel NAME] [--max-curses N] [--no-engine] [--min-rally N]

Build: the charged-heavy Retaliate bruiser (scripts/raider_charged.py) with The
Night of Dregs locked into a normal Red slot. Its three effects (wiki.gg):
  - Status Ailment Gauges Slowly Increase Attack Power: while any of *your*
    status bars has buildup, +4% damage every 20 s, max 10 stacks; resets after
    30 s with no buildup. (Own bar: the Libra relic's Crossed Legs gesture
    exists to feed it.) The user rejects the Crossed Legs trick, so relics with
    that effect are excluded; the bar is fed by Raider's own buildup curses.
  - Attacks Inflict Rot when Damage is Taken: 25 rot per weapon hit for 12 s
    after taking damage. Raider takes hits on purpose.
  - Rot in Vicinity Causes Continuous HP Recovery: (0.15% max HP + 15)/s for
    15 s whenever rot lands on you, an ally, or a nearby enemy.

Ailment engine (computed per loadout in ailments(); numbers from
scripts/executor_sleep.py, wiki.gg buildup values, other sizes guessed):
  - `Taking Damage Causes X Buildup` and `X Buildup When Below Max HP` curses
    keep Raider's own bar filled, which keeps the Dregs ramp going. Below-Max
    curses keep it going between fights too (Raider is rarely at full HP).
  - Each self-proc costs HP (penalties, inside the eHP product). Self-rot procs
    also trigger the Dregs regen (sustain), which largely pays the rot back.
  - `Improved X Resistance` lowers procs without stopping the buildup, so it
    keeps the ramp and cuts the HP cost.
  - Death and Sleep curses stay disqualified.

Otherwise scoring is as in scripts/raider_charged.py (CLAUDE.md "Weighing effects").
"""
import argparse
import math
import itertools
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
import buildfile  # noqa: E402

DB = Path(__file__).resolve().parent.parent / "mfk-relicdb.json"

POINTS_PER_PCT = 0.4  # per 1% of total damage or of effective HP (CLAUDE.md)

# Share of this build's total damage each scope covers (CLAUDE.md "Coverage").
# Weapon shares are how often each class ends up as the main weapon across runs.
COVERAGE = {
    "all": 1.0,  # everything is physical: charged heavies, Retaliate, Totem Stela
    "greataxe": 0.4,  # guess: starting weapon, upgraded by common drops
    "colossal": 0.2,  # guess: needs a drop
    "great_hammer": 0.15,  # guess: needs a drop
    "colossal_sword": 0.03,  # guess: off-plan, but Raider can wield one
    "skill": 0.15,  # guess: charged Retaliate (+50%, shockwave) is a real damage source
    "crit": 0.03,  # guess: crits after stance breaks
    "initial": 0.04,  # guess: first light attack of a chain; this build leads with charged heavies
}

# Reference fight model for sustain (CLAUDE.md "Fight model"). All guesses.
INCOMING = {"physical": 0.6, "fire": 0.1, "holy": 0.1, "lightning": 0.1, "magic": 0.1}  # share of damage taken
AFFINITY = ("fire", "holy", "lightning", "magic")
FIGHT_HP_BUDGET = 3.0  # max-HP bars absorbed per fight: base HP + flasks + baseline regen
ALLY_FACTOR = 0.5  # each ally's eHP vs. your own
ALLIES = 2

# Ailment model. All guesses unless marked wiki.gg; shared with scripts/executor_sleep.py.
FIGHT_SECONDS = 150
HITS_TAKEN = 30  # hits taken per fight: Retaliate eats hits on purpose (guess)
BELOW_85_UPTIME = 0.7  # share of the fight at 85% HP or lower: Raider lives low (guess)
BASE_RESIST = 300  # Raider's resistance to each ailment, late run (guess)
PROC_CYCLE = 20  # seconds per proc + immunity: caps procs per fight (guess)
MAX_HP = 1200  # guess, for the flat +15 HP/s of the Dregs regen
# curse -> (ailment, buildup per hit) (wiki.gg)
ON_HIT = {
    "Taking Damage Causes Poison Buildup": ("poison", 52),
    "Taking Damage Causes Rot Buildup": ("rot", 44),
    "Taking Damage Causes Blood Loss Buildup": ("blood", 44),
    "Taking Damage Causes Frost Buildup": ("frost", 44),
    "Taking Damage Causes Madness Buildup": ("madness", 40),
}
# curse -> (ailment, buildup per second at <= 85% HP) (wiki.gg)
BELOW_MAX = {
    "Poison Buildup When Below Max HP": ("poison", 2 / 0.22),
    "Rot Buildup When Below Max HP": ("rot", 2 / 0.24),
}
# Max-HP bars lost per self-proc (guess, as in executor_sleep.py).
PROC_COST = {"poison": 0.2, "rot": 0.3, "blood": 0.2, "frost": 0.25, "madness": 0.3}
RESIST_FAMILY = {
    "poison": "Improved Poison Resistance",
    "rot": "Improved Rot Resistance",
    "blood": "Improved Blood Loss Resistance",
    "frost": "Improved Frost Resistance",
    "madness": "Improved Madness Resistance",
}
RESIST_SIZES = [75, 110, 130]  # wiki.gg

DREGS = "R00844"
GAUGE = "Status Ailment Gauges Slowly Increase Attack Power"
ROT_HEAL = "Rot in Vicinity Causes Continuous HP Recovery"
PR_VICINITY = "Poison & Rot in Vicinity Increases Attack Power"
# Average Dregs ramp (% damage), by what feeds Raider's own bar (guesses; +4% per 20 s, max 10):
GAUGE_NATURAL = 4.8  # enemy-inflicted buildup only: ramp often resets
GAUGE_ON_HIT = 16  # a Taking Damage curse: ramp runs all fight, resets between fights
GAUGE_BELOW_MAX = 20  # a Below Max HP curse: ramp also carries between fights
ENEMY_ROT_BARS = 0.2  # Dregs regen from rot it puts on enemies (guess: ~1 proc per fight, as executor_sleep.py)
SELF_ROT_BARS = (0.0015 + 15 / MAX_HP) * 15  # Dregs regen per self-rot proc (wiki.gg formula)
PR_SIZE = 10  # % attack for Poison & Rot in Vicinity (guess: size unpublished)
ENEMY_PR_PROCS = 1.5  # enemy poison/rot procs per fight from Dregs rot and poison weapons (guess)
EXCLUDE = 'Gesture "Crossed Legs" Builds Up Madness'  # user: no Crossed Legs trick


class Pct(float):
    """A percentage effect that combines multiplicatively in breakdown().

    Its float value is the linear (single-effect) weight, used for ranking relics.
    """

    def __new__(cls, points, kind, scope, size):
        obj = super().__new__(cls, points)
        obj.kind, obj.scope, obj.size = kind, scope, size
        return obj


def pct(sizes, scope="all"):
    """Tier weights for a damage buff of `sizes` percent over `scope`."""
    return [Pct(POINTS_PER_PCT * s * COVERAGE[scope], "damage", scope, s) for s in sizes]


def ehp(sizes):
    """Tier weights for a self max-HP-like gain: multiplies self eHP by (1 + `sizes` percent)."""
    return [Pct(POINTS_PER_PCT * s, "maxhp", "self", s) for s in sizes]


def negation(sizes, scope):
    """Tier weights for `sizes` percent damage negation of `scope`.

    "affinity" covers every element; "all" covers every damage type.
    """
    if scope == "all":
        share = sum(INCOMING.values())
    elif scope == "affinity":
        share = sum(INCOMING[t] for t in AFFINITY)
    else:
        share = INCOMING[scope]
    return [Pct(POINTS_PER_PCT * share * (100 / (100 - s) - 1) * 100, "negation", scope, s) for s in sizes]


def damage_points(buffs):
    """Points for a set of damage Pct buffs: multiplicative within a scope, scopes by coverage."""
    mult = {}
    for b in buffs:
        mult[b.scope] = mult.get(b.scope, 1.0) * (1 + b.size / 100)
    sub = [sc for sc in COVERAGE if sc != "all"]
    narrow = 1 - sum(COVERAGE[sc] for sc in sub) + sum(COVERAGE[sc] * mult.get(sc, 1.0) for sc in sub)
    total = mult.get("all", 1.0) * narrow
    return POINTS_PER_PCT * (total - 1) * 100


def sustain_points(effects, maxhp_extra=(), bars_extra=0.0):
    """Points for self-sustain Pct effects, combined into one effective-HP product.

    `maxhp_extra` holds additional max-HP percentages (e.g. from curses).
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
    taken = INCOMING["physical"] * keep.get("physical", 1.0)
    taken += sum(INCOMING[t] * aff * keep.get(t, 1.0) for t in AFFINITY)
    taken *= keep.get("all", 1.0) / sum(INCOMING.values())
    return POINTS_PER_PCT * (maxhp * (1 + bars / FIGHT_HP_BUDGET) / taken - 1) * 100


def heal(per_fight):
    """Tier weights for self-healing worth `per_fight` max-HP bars over the reference fight."""
    return [Pct(POINTS_PER_PCT * h / FIGHT_HP_BUDGET * 100, "heal", "self", h) for h in per_fight]


def team(sizes):
    """Tier weights for an eHP gain of `sizes` percent for each ally (added, not multiplied)."""
    return [POINTS_PER_PCT * s * ALLY_FACTOR * ALLIES for s in sizes]


# category -> family -> list of weights indexed by tier (base = tier 0, "+1" = tier 1, ...)
# Categories are reported separately so damage and sustain compare across builds.
# Stamina effects (incl. Endurance and the stamina half of the [Raider] buff) are
# deliberately unweighted: nice to have at best.
CATEGORIES = {
    "damage": {
        "Physical Attack Up": pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
        "Attack power increased for each Night Invader defeated": pct([20]),  # meta-top
        "Attack power increased for each evergaol prisoner defeated": pct([5]),  # guess: size and evergaol count unknown
        "[Raider] Damage taken while using Character Skill improves attack power and stamina": pct([5]),  # +10% x ~0.5 uptime (20 s)
        "Taking attacks improves attack power": pct([5]),  # guess: ~10% x 0.5 uptime; Raider takes hits on purpose
        "Attacks Inflict Rot when Damage is Taken": pct([4]),  # guess: enemy rot ticks after you get hit (as executor_sleep.py)
        "Improved Melee Attack Power": pct([5]),  # wiki.gg (Will of the Balancers)
        "Improved Greataxe Attack Power": pct([10], "greataxe"),  # size guessed
        "Improved Colossal Weapon Attack Power": pct([10], "colossal"),  # size guessed
        "Improved Great Hammer Attack Power": pct([10], "great_hammer"),  # size guessed
        "Improved Colossal Sword Attack Power": pct([10], "colossal_sword"),  # size guessed
        "Improved Attack Power with 3+ Greataxes Equipped": pct([1.5], "greataxe"),  # guess: ~10% x 0.15 availability
        "Improved Attack Power with 3+ Colossal Weapons Equipped": pct([1.5], "colossal"),
        "Improved Attack Power with 3+ Great Hammers Equipped": pct([1.5], "great_hammer"),
        "Improved Skill Attack Power": pct([15], "skill"),  # wiki.gg (Will of the Balancers)
        "Improved Critical Hits": pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
        "Improved Initial Standard Attack": pct([15], "initial"),  # +15% first light attack (wiki.gg)
        "Improved Stance-Breaking when Two-Handing": [4],  # hand-weighted: charged heavies are the stagger tool
        "Improved Stance-Breaking when Wielding Two Armaments": [1],  # hand-weighted: build two-hands
        "Strength": [0, 1.5, 2, 3],  # guess; Str S scaling
    },
    "sustain": {
        # Self
        # Rally: meta anchor, non-negotiable for melee. Base heals 1.5 bars per fight
        # (50% eHP on its own); +1/+2 heal 25%/35% more. Charged heavies proc it well,
        # Retaliate doesn't.
        "Partial HP Restoration upon Post-Damage Attacks": heal([1.5, 1.875, 2.025]),
        "HP Restoration upon Greataxe Attacks": heal([0.12]),  # guess: 0.3 bars x 0.4 coverage
        "HP Restoration upon Colossal Weapon Attacks": heal([0.06]),  # guess: 0.3 x 0.2
        "HP Restoration upon Great Hammer Attacks": heal([0.045]),  # guess: 0.3 x 0.15
        "Defeating enemies near Totem Stela restores HP": heal([0.2]),  # guess; buffed 1.03.2
        "Continuous HP Recovery": heal([0.25]),  # guess
        "Slowly restore HP for self and nearby allies when HP is low": heal([0.3]),  # guess; Raider lives low
        "Improved Flask HP Restoration": heal([0.1]),  # +10% of ~1 bar of flask healing
        "HP restored when using medicinal boluses, etc.": heal([0.03, 0.05]),  # guess
        "Increased Maximum HP": ehp([10]),  # guess: size unsourced
        "Max HP increased for each great enemy defeated at a Great Church.": ehp([2.5]),  # guess: ~5% x 0.5 availability
        "Vigor": ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
        # Team
        "Flask Also Heals Allies": team([10]),  # guess
        "Defeating enemies restores HP for allies but not for self": team([2.5]),  # guess
        # Defense
        # Enemies hit by Retaliate deal -13% for 13 s; ~0.4 uptime on the target hitting you (guess).
        "[Raider] Hit With Character Skill to Reduce Enemy Attack Power": negation([5.2], "all"),
        "Improved Physical Damage Negation": negation([8, 10.5, 12], "physical"),  # base guessed
        "Improved Affinity Damage Negation": negation([6, 10.5, 12], "affinity"),
        "Improved Damage Negation at Low HP": ehp([4]),  # guess: Raider spends more time at low HP
        "Improved Poise & Damage Negation When Knocked Back by Damage": [2],  # hand-weighted
        "Poise": [0, 2, 2.5, 3],  # hand-weighted: trading hits through charged heavies
        "Improved Poise Near Totem Stela": [1],  # hand-weighted; buffed 1.03.2
        "Fire Damage Negation Up": negation([10], "fire"),  # guessed
        "Improved Fire Damage Negation": negation([10, 15, 16], "fire"),
        "Holy Damage Negation Up": negation([10], "holy"),
        "Improved Holy Damage Negation": negation([10, 15, 16], "holy"),
        "Lightning Damage Negation Up": negation([10], "lightning"),
        "Improved Lightning Damage Negation": negation([10, 15, 16], "lightning"),
        "Magic Damage Negation Up": negation([10], "magic"),
        "Improved Magic Damage Negation": negation([10, 15, 16], "magic"),
        # Stat swaps that cost Vigor
        "[Raider] Improved Arcane, Reduced Vigor": [-2],  # Arcane unused on this build
        "[Raider] Improved Mind and Intelligence, Reduced Vigor and Endurance": [-4],
    },
    "utility": {
        "Character Skill Cooldown Reduction": [0, 2, 3, 4],  # more Retaliate counters; cooldown unpublished
        "Ultimate Art Auto Charge": [0, 3, 4, 5],  # Totem Stela: AoE + team +15% physical
        "Defeating enemies fills more of the Art gauge": [2, 3],
        "Critical hits fill more of the Art gauge": [1, 1.5],
        "[Raider] Duration of Ultimate Art extended": [2],  # 20 -> 30 s of team buff
        "Items confer effect to all nearby allies": [0.5],
    },
}
# Weights computed per loadout in breakdown(), from the ailment model.
ENGINE = {
    GAUGE: "damage",
    ROT_HEAL: "sustain",
    PR_VICINITY: "damage",
    **{fam: "sustain" for fam in RESIST_FAMILY.values()},
}

WEIGHTS = {fam: w for fams in CATEGORIES.values() for fam, w in fams.items()}
CATEGORY = {fam: cat for cat, fams in CATEGORIES.items() for fam in fams}
CATEGORY.update(ENGINE)

# Attack buffs: every copy counts, across tiers and duplicates.
STACKING = {
    "Physical Attack Up",
    "Improved Melee Attack Power",
    "Improved Skill Attack Power",
    "Improved Initial Standard Attack",
    "Improved Greataxe Attack Power",
    "Improved Colossal Weapon Attack Power",
    "Improved Great Hammer Attack Power",
    "Improved Colossal Sword Attack Power",
    "Improved Attack Power with 3+ Greataxes Equipped",
    "Improved Attack Power with 3+ Colossal Weapons Equipped",
    "Improved Attack Power with 3+ Great Hammers Equipped",
}
RALLY = "Partial HP Restoration upon Post-Damage Attacks"  # non-negotiable for melee (CLAUDE.md)


def rally_tier(relics):
    """Best rally tier in `relics` (0 = base), or -1 without rally."""
    return max((family(e["text"])[1] for r in relics for e in r.effects if family(e["text"])[0] == RALLY), default=-1)

# Prefix rules for effects not listed above.
PREFIX_WEIGHTS = [
    ("Starting armament deals", -1, "damage"),  # converts the physical starting Greataxe
    ("Starting armament inflicts blood loss", 1, "damage"),  # guess: bleed on slow heavy hits, starting weapon only
    ("Starting armament inflicts poison", 1, "damage"),  # guess: poison ticks; also feeds Poison & Rot in Vicinity
]

DORMANT_OK = {"Greataxes": 0, "Colossal Weapons": 0, "Great Hammers": 0, "Colossal Swords": -1}
DORMANT_BAD = -8
DORMANT_EXTRA = -3  # per Dormant Power beyond the first

DISQUALIFY = -1000
CURSE_PENALTY = {
    "Taking Damage Causes Death Buildup": DISQUALIFY,  # Raider takes hits on purpose
    "Taking Damage Causes Sleep Buildup": DISQUALIFY,
    "Taking Damage Causes Poison Buildup": -1,  # plus HP per proc in the ailment model
    "Taking Damage Causes Rot Buildup": -1,  # plus HP per proc in the ailment model
    "Taking Damage Causes Frost Buildup": -1,  # plus HP per proc in the ailment model
    "Taking Damage Causes Blood Loss Buildup": -1,  # plus HP per proc in the ailment model
    "Taking Damage Causes Madness Buildup": -2,  # plus HP per proc; also drains FP
    "Ultimate Art Charging Impaired": -4,  # Totem is a bonus here, not the core loop
    "Reduced Intelligence and Dexterity": -0.5,
    "Reduced Dexterity and Faith": -0.5,
    "Reduced Strength and Intelligence": -2.5,  # Str S
    "Reduced Faith and Strength": -2.5,
    "Reduced Rune Acquisition": -1,
    "Repeated Evasions Lower Damage Negation": -0.5,
    "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
    "Reduced Damage Negation for Flask Usages": -2.5,
    "Reduced Flask HP Restoration": -3,
    "Near Death Reduces Max HP": -4,  # Raider lives low
    "All Resistances Down": -3,
    "Lower Attack When Below Max HP": -5,  # Raider is rarely at max HP
    "Poison Buildup When Below Max HP": -1,  # plus HP per proc in the ailment model
    "Rot Buildup When Below Max HP": -1,  # plus HP per proc in the ailment model
    "Reduced Vigor and Arcane": 0,  # scored through CURSE_MAXHP; Arcane is free
    "Continuous HP Loss": -4,
}
DUP_CURSE = -1  # extra per repeat of the same curse (not applied to engine curses)
ENGINE_CURSES = set(ON_HIT) | set(BELOW_MAX)
# Curses that lower max HP, as a percentage, applied inside the eHP product.
CURSE_MAXHP = {
    "Reduced Vigor and Arcane": -5,  # guess: mirrors the Vigor +3 relic (+5% max HP)
}
UNVERIFIED = -0.5

# name -> (normal colors, deep colors); "W" = any
VESSELS = {
    "Raider's Urn": ("RGG", "RGG"),
    "Raider's Goblet": ("RBY", "RBY"),
    "Raider's Chalice": ("RRW", "RYY"),
    "Soot-Covered Raider's Urn": ("BBG", "BBG"),
    "Sealed Raider's Urn": ("GGR", "YBB"),
    "Decrepit Raider's Goblet": ("YYG", "YYG"),
    "Forgotten Raider's Goblet": ("YBR", "RGW"),
    "Sacred Erdtree Grail": ("YYY", "YYY"),
    "Spirit Shelter Grail": ("GGG", "GGG"),
    "Giant's Cradle Grail": ("BBB", "BBB"),
    "Scadutree Grail": ("RRR", "RRR"),
}


TIER_RE = re.compile(r"^(.*?) \+(\d+)$")
DORMANT_RE = re.compile(r"^Dormant Power Helps Discover (.+)$")


def family(text):
    m = TIER_RE.match(text)
    return (m.group(1), int(m.group(2))) if m else (text, 0)


def effect_value(text):
    """(family, weight, category) for one effect."""
    fam, tier = family(text)
    if fam in WEIGHTS:
        w = WEIGHTS[fam]
        return fam, w[min(tier, len(w) - 1)], CATEGORY[fam]
    for prefix, w, cat in PREFIX_WEIGHTS:
        if text.startswith(prefix):
            return fam, w, cat
    return fam, 0, "utility"


class Relic:
    def __init__(self, raw):
        r = raw["relic"]
        self.id = raw["relic_id"]
        self.name = r["name"]
        self.color = r["color"][0]
        self.kind = r["kind"]
        self.effects = r["effects"]
        self.unverified = [f.split(":", 1)[1] for f in r["flags"] if f.startswith("unverified_effect:")]
        self.fams = {}  # family -> best value on this relic (non-stacking families)
        self.stack = []  # (family, value) for every copy of a STACKING family
        self.cats = {}  # family -> category
        self.dormant = []
        self.curses = []
        self.engine = {}  # ENGINE family -> best tier on this relic
        self.excluded = any(e["text"] == EXCLUDE for e in self.effects)
        for e in self.effects:
            m = DORMANT_RE.match(e["text"])
            fam, tier = family(e["text"])
            if m:
                self.dormant.append(m.group(1))
            elif fam in ENGINE:
                self.engine[fam] = max(self.engine.get(fam, -1), tier)
                self.cats[fam] = ENGINE[fam]
            else:
                fam, v, cat = effect_value(e["text"])
                self.cats[fam] = cat
                if fam in STACKING:
                    self.stack.append((fam, v))
                elif v > self.fams.get(fam, float("-inf")):
                    self.fams[fam] = v
            if e["curse"]:
                self.curses.append(e["curse"])
        self.solo = score([self])

    def fits(self, slot):
        return slot == "W" or slot == self.color


def ailments(curses, engine):
    """Self-inflicted buildup per fight and procs per fight, by ailment."""
    buildup = {}
    for c, n in curses.items():
        if c in ON_HIT:
            a, b = ON_HIT[c]
            buildup[a] = buildup.get(a, 0) + n * b * HITS_TAKEN
        elif c in BELOW_MAX:
            a, rate = BELOW_MAX[c]
            buildup[a] = buildup.get(a, 0) + n * rate * BELOW_85_UPTIME * FIGHT_SECONDS
    procs = {}
    for a, b in buildup.items():
        tier = engine.get(RESIST_FAMILY[a], -1)
        resist = BASE_RESIST + (RESIST_SIZES[tier] if tier >= 0 else 0)
        procs[a] = min(b / resist, FIGHT_SECONDS / PROC_CYCLE)
    return buildup, procs


def uptime(procs, seconds):
    """Share of the fight covered by a `seconds` buff triggered `procs` times at random."""
    return 1 - math.exp(-procs * seconds / FIGHT_SECONDS)


def breakdown(relics, report=None):
    """Score split into damage / sustain / utility / penalties; values sum to the total.

    If `report` is a dict, the ailment model's numbers are written into it.
    """
    parts = dict.fromkeys(("damage", "sustain", "utility", "penalties"), 0.0)
    pcts = []  # multiplicative effects, combined after the loop
    best = {}
    cats = {}
    curses = {}
    dormant = []
    engine = {}
    for r in relics:
        cats.update(r.cats)
        for fam, t in r.engine.items():
            engine[fam] = max(engine.get(fam, -1), t)
        # Attack buffs and negative families (stat swaps) always apply;
        # other positives take the max.
        always = r.stack + [(fam, v) for fam, v in r.fams.items() if v < 0]
        for fam, v in always:
            if isinstance(v, Pct):
                pcts.append(v)
            else:
                parts[r.cats[fam]] += v
        for fam, v in r.fams.items():
            if v > best.get(fam, 0):
                best[fam] = v
        for c in r.curses:
            curses[c] = curses.get(c, 0) + 1
        dormant += r.dormant
        parts["penalties"] += UNVERIFIED * len(r.unverified)
    for fam, v in best.items():
        if isinstance(v, Pct):
            pcts.append(v)
        else:
            parts[cats[fam]] += v

    # Ailment engine
    buildup, procs = ailments(curses, engine)
    gain = []
    if GAUGE in engine:
        if any(c in BELOW_MAX for c in curses):
            ramp = GAUGE_BELOW_MAX
        elif any(c in ON_HIT for c in curses):
            ramp = GAUGE_ON_HIT
        else:
            ramp = GAUGE_NATURAL
        gain.append(Pct(0, "damage", "all", ramp))
    regen = 0.0
    if ROT_HEAL in engine:
        regen = ENEMY_ROT_BARS + SELF_ROT_BARS * procs.get("rot", 0)
        pcts.append(Pct(0, "heal", "self", regen))
    if PR_VICINITY in engine:
        pr = ENEMY_PR_PROCS + procs.get("poison", 0) + procs.get("rot", 0)  # self procs count (unverified)
        gain.append(Pct(0, "damage", "all", PR_SIZE * uptime(pr, 20)))
    cost = sum(PROC_COST[a] * p for a, p in procs.items())

    parts["damage"] += damage_points([p for p in pcts if p.kind == "damage"] + gain)
    selfs = [p for p in pcts if p.kind != "damage"]
    clean = sustain_points(selfs)
    parts["sustain"] += clean
    cursed = [CURSE_MAXHP[c] for c, n in curses.items() if c in CURSE_MAXHP for _ in range(n)]
    parts["penalties"] += sustain_points(selfs, cursed, -cost) - clean
    for c, n in curses.items():
        dup = 0 if c in ENGINE_CURSES else DUP_CURSE * (n - 1)
        parts["penalties"] += CURSE_PENALTY.get(c, -2) * n + dup
    if report is not None:
        report.update(
            buildup={a: round(b) for a, b in buildup.items()},
            procs={a: round(p, 1) for a, p in procs.items()},
            ramp_pct=gain[0].size if GAUGE in engine else 0,
            dregs_regen_bars=round(regen, 2),
            proc_cost_bars=round(cost, 2),
        )
    for d in dormant:
        parts["penalties"] += DORMANT_OK.get(d, DORMANT_BAD)
    parts["penalties"] += DORMANT_EXTRA * max(0, len(dormant) - 1)
    return parts


def score(relics):
    return sum(breakdown(relics).values())


def format_parts(parts):
    return "  ".join(f"{k} {v:.1f}" for k, v in parts.items())


def load():
    data = json.loads(DB.read_text())
    return [Relic(r) for r in data["relics"] if r["status"] == "active"]


def curse_count(relics):
    return sum(len(r.curses) for r in relics)


def top_triples(pool, colors, per_slot, keep, max_curses, context=(), require=None, min_rally=-1):
    """Best relic triples (by triple score) for the given slot colors.

    Keeps the best `keep` / 2 triples with rally and the best `keep` / 2
    without. A side-only score credits rally fully even when the other side
    already carries a better copy, so a single list fills with rally triples
    and drops strong rally-less ones.
    """
    pool = [r for r in pool if len(r.curses) <= max_curses]
    cands = [sorted((r for r in pool if r.fits(c)), key=lambda r: -r.solo)[:per_slot] for c in colors]
    if require:
        cands = [cs + [r for r in pool if r.id == require and r.fits(c) and r not in cs] for c, cs in zip(colors, cands)]
    seen = set()
    out = []
    for combo in itertools.product(*cands):
        ids = frozenset(r.id for r in combo)
        if len(ids) < 3 or ids in seen or curse_count(combo) > max_curses:
            continue
        if require and require not in ids:
            continue
        if rally_tier(combo) < min_rally:
            continue
        seen.add(ids)
        out.append((score(combo + tuple(context)), combo))
    out.sort(key=lambda t: -t[0])
    with_rally = [t for t in out if any(RALLY in r.fams for r in t[1])]
    without = [t for t in out if not any(RALLY in r.fams for r in t[1])]
    return with_rally[: keep // 2] + without[: keep // 2]


def search(relics, normal, deep, per_slot, keep, max_curses=99, no_engine=False, min_rally=-1):
    relics = [r for r in relics if not r.excluded]
    if no_engine:  # comparison: no self-buildup curses, Dregs ramp from enemy buildup only
        relics = [r for r in relics if not ENGINE_CURSES & set(r.curses)]
    dregs = [r for r in relics if r.id == DREGS]
    # Rank relics by what they add next to Dregs, so engine curses and
    # resistances make the per-slot cut.
    base = score(dregs)
    for r in relics:
        r.solo = score([r] + dregs) - base if r.id != DREGS else r.solo
    std = [r for r in relics if r.kind == "standard" and r.solo > DISQUALIFY / 2]
    dp = [r for r in relics if r.kind == "deep" and r.solo > DISQUALIFY / 2]
    nt = top_triples(std, normal, per_slot, keep, max_curses, require=DREGS)
    # Deep triples are ranked with Dregs present, so engine curses get credit.
    # Rally +2 only exists on deep relics, so --min-rally filters the deep side.
    dt = top_triples(dp, deep, per_slot, keep, max_curses, context=dregs, min_rally=min_rally)
    results = []
    for _, n in nt:
        for _, d in dt:
            if curse_count(n + d) <= max_curses:
                results.append((score(n + d), n, d))
    results.sort(key=lambda t: -t[0])
    return results


def describe(total, n, d, normal, deep):
    report = {}
    lines = [f"score {total:.1f}  ({format_parts(breakdown(n + d, report))})", f"  engine: {report}"]
    all_curses = []
    dormant = []
    flags = []
    for label, colors, rs in (("normal", normal, n), ("deep", deep, d)):
        for slot, r in zip(colors, rs):
            effs = "; ".join(e["text"] + (f" [curse: {e['curse']}]" if e["curse"] else "") for e in r.effects)
            lines.append(f"  {label} {slot}: {r.id} {r.name} ({r.color}) solo={r.solo:.1f} :: {effs}")
            all_curses += r.curses
            dormant += r.dormant
            flags += [f"{r.id}: {u}" for u in r.unverified]
    rally = [r.id for r in n + d if RALLY in r.fams]
    lines.append(f"  rally: {rally or 'MISSING (non-negotiable for melee)'}")
    lines.append(f"  curses ({len(all_curses)}): {all_curses}")
    lines.append(f"  dormant: {dormant or 'none'}")
    lines.append(f"  unverified: {flags or 'none'}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--vessel")
    ap.add_argument("--per-slot", type=int, default=80)
    ap.add_argument("--keep", type=int, default=2000)
    ap.add_argument("--max-curses", type=int, default=99, help="cap on total curses per loadout")
    ap.add_argument("--no-engine", action="store_true", help="drop relics with self-buildup curses")
    ap.add_argument("--min-rally", type=int, default=-1, help="require a deep rally relic of at least this tier")
    buildfile.add_args(ap)
    args = ap.parse_args()
    relics = load()
    summary = []
    out = buildfile.Collector(args, "Raider")
    for name, (normal, deep) in VESSELS.items():
        if args.vessel and args.vessel != name:
            continue
        if "R" not in normal and "W" not in normal:
            continue  # no slot for The Night of Dregs (Red)
        res = search(relics, normal, deep, args.per_slot, args.keep, args.max_curses, args.no_engine, args.min_rally)
        best = res[0][1] + res[0][2]
        out.add(name, normal, deep, res, breakdown)
        has_rally = any(RALLY in r.fams for r in best)
        summary.append((res[0][0], name, breakdown(best), has_rally))
        print(f"=== {name}  normal {normal} / deep {deep}")
        for total, n, d in res[: args.top]:
            print(describe(total, n, d, normal, deep))
        print()
    print("=== summary")
    for s, name, parts, has_rally in sorted(summary, key=lambda t: -t[0]):
        print(f"  {s:6.1f}  {name:30}  {format_parts(parts)}" + ("" if has_rally else "  NO RALLY"))

    out.write()

if __name__ == "__main__":
    # The search now runs on the shared engine (scripts/scoring, scripts/configs/raider_dregs.py).
    # The code above stays until the parity tests that compare against it are retired.
    from scoring.cli import run

    run("raider_dregs")
