"""Raider: The Night of Dregs (R00844). Tables from the original scripts/raider_dregs.py.

The charged-heavy Retaliate bruiser (raider_charged) with The Night of Dregs locked
into a normal Red slot. Its three effects (wiki.gg):
  - Status Ailment Gauges Slowly Increase Attack Power: while any of *your* status
    bars has buildup, +4% damage every 20 s, max 10 stacks; resets after 30 s with
    no buildup. Relics with the Crossed Legs gesture are excluded (you reject that
    trick), so Raider's own buildup curses feed the bar.
  - Attacks Inflict Rot when Damage is Taken: 25 rot per weapon hit for 12 s after
    taking damage. Raider takes hits on purpose.
  - Rot in Vicinity Causes Continuous HP Recovery: (0.15% max HP + 15)/s for 15 s
    whenever rot lands on you, an ally, or a nearby enemy.

Ailment engine (scoring/ailments.py): buildup curses keep Raider's own bar filled,
which keeps the ramp going (Below-Max curses carry it between fights). Each self-proc
costs HP (penalties, inside the eHP product); self-rot procs also trigger the Dregs
regen. `Improved X Resistance` lowers procs without stopping the buildup.
"""
from scoring import DISQUALIFY, Build, Pct
from scoring.ailments import BELOW_MAX, ON_HIT, AilmentModel

ON_HIT_DREGS = {c: v for c, v in ON_HIT.items() if v[0] not in ("sleep", "death")}  # Death/Sleep stay disqualified
AILMENTS = AilmentModel(
    fight_seconds=150,
    hits_taken=30,  # Retaliate eats hits on purpose (guess)
    below_uptime=0.7,  # share of the fight at 85% HP or lower: Raider lives low (guess)
    base_resist=300,  # Raider's resistance to each ailment, late run (guess)
    proc_cycle={"other": 20},  # seconds per proc + immunity (guess)
    on_hit=ON_HIT_DREGS,
)
MAX_HP = 1200  # guess, for the flat +15 HP/s of the Dregs regen
# Max-HP bars lost per self-proc (guess, as in executor_sleep).
PROC_COST = {"poison": 0.2, "rot": 0.3, "blood": 0.2, "frost": 0.25, "madness": 0.3}
ENGINE_CURSES = frozenset(ON_HIT_DREGS) | frozenset(BELOW_MAX)

DREGS = "R00844"
GAUGE = "Status Ailment Gauges Slowly Increase Attack Power"
ROT_HEAL = "Rot in Vicinity Causes Continuous HP Recovery"
PR_VICINITY = "Poison & Rot in Vicinity Increases Attack Power"
RESISTS = ("Improved Poison Resistance", "Improved Rot Resistance", "Improved Blood Loss Resistance",
           "Improved Frost Resistance", "Improved Madness Resistance")
ENGINE = {GAUGE, ROT_HEAL, PR_VICINITY, *RESISTS}  # scored per loadout from the ailment model
# Average Dregs ramp (% damage), by what feeds Raider's own bar (guesses; +4% per 20 s, max 10):
GAUGE_NATURAL = 4.8  # enemy-inflicted buildup only: ramp often resets
GAUGE_ON_HIT = 16  # a Taking Damage curse: ramp runs all fight, resets between fights
GAUGE_BELOW_MAX = 20  # a Below Max HP curse: ramp also carries between fights
ENEMY_ROT_BARS = 0.2  # Dregs regen from rot it puts on enemies (guess: ~1 proc per fight)
SELF_ROT_BARS = (0.0015 + 15 / MAX_HP) * 15  # Dregs regen per self-rot proc (wiki.gg formula)
PR_SIZE = 10  # % attack for Poison & Rot in Vicinity (guess: size unpublished)
ENEMY_PR_PROCS = 1.5  # enemy poison/rot procs per fight from Dregs rot and poison weapons (guess)
EXCLUDE = 'Gesture "Crossed Legs" Builds Up Madness'  # you: no Crossed Legs trick
RALLY = "Partial HP Restoration upon Post-Damage Attacks"


def rally_tier(relics):
    """Best rally tier in `relics` (0 = base), or -1 without rally."""
    return max((t for r in relics for f, t, _ in r.parsed if f == RALLY), default=-1)


class Config(Build):
    nightfarer = "Raider"
    PARAMS = {"no_engine": False, "min_rally": -1}
    PARAM_ARGS = {
        "no_engine": {"help": "drop relics with self-buildup curses"},
        "min_rally": {"help": "require a deep rally relic of at least this tier"},
    }
    dup_curse_exempt = ENGINE_CURSES

    coverage = {
        "all": 1.0,  # everything is physical: charged heavies, Retaliate, Totem Stela
        "greataxe": 0.4,  # guess: starting weapon, upgraded by common drops
        "colossal": 0.2,  # guess: needs a drop
        "great_hammer": 0.15,  # guess: needs a drop
        "colossal_sword": 0.03,  # guess: off-plan, but Raider can wield one
        "skill": 0.15,  # guess: charged Retaliate (+50%, shockwave) is a real damage source
        "crit": 0.03,  # guess: crits after stance breaks
        "initial": 0.04,  # guess: first light attack of a chain; this build leads with charged heavies
    }

    incoming = {"physical": 0.6, "fire": 0.1, "holy": 0.1, "lightning": 0.1, "magic": 0.1}  # share of damage taken

    stacking = frozenset({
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
    })

    prefix_weights = [
        ("Starting armament deals", -1, "damage"),  # converts the physical starting Greataxe
        ("Starting armament inflicts blood loss", 1, "damage"),  # guess: bleed on slow heavy hits, starting weapon only
        ("Starting armament inflicts poison", 1, "damage"),  # guess: poison ticks; also feeds Poison & Rot in Vicinity
    ]

    dormant_ok = {"Greataxes": 0, "Colossal Weapons": 0, "Great Hammers": 0, "Colossal Swords": -1}

    curse_penalty = {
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

    curse_maxhp = {
        "Reduced Vigor and Arcane": -5,  # guess: mirrors the Vigor +3 relic (+5% max HP)
    }

    vessels = {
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

    def make_categories(self):
        # Engine families are scored per loadout in hook_effects(), not through the tables.
        tables = {"damage": self.damage_table(), "sustain": self.sustain_table(), "utility": self.utility_table()}
        return {cat: {f: w for f, w in fams.items() if f not in ENGINE} for cat, fams in tables.items()}

    def damage_table(self):
        return {
    "Physical Attack Up": self.pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
    "Attack power increased for each Night Invader defeated": self.pct([20]),  # meta-top
    "Attack power increased for each evergaol prisoner defeated": self.pct([5]),  # guess: size and evergaol count unknown
    "[Raider] Damage taken while using Character Skill improves attack power and stamina": self.pct([5]),  # +10% x ~0.5 uptime (20 s)
    "Taking attacks improves attack power": self.pct([5]),  # guess: ~10% x 0.5 uptime; Raider takes hits on purpose
    "Attacks Inflict Rot when Damage is Taken": self.pct([4]),  # guess: enemy rot ticks after you get hit (as executor_sleep.py)
    "Improved Melee Attack Power": self.pct([5]),  # wiki.gg (Will of the Balancers)
    "Improved Greataxe Attack Power": self.pct([10], "greataxe"),  # size guessed
    "Improved Colossal Weapon Attack Power": self.pct([10], "colossal"),  # size guessed
    "Improved Great Hammer Attack Power": self.pct([10], "great_hammer"),  # size guessed
    "Improved Colossal Sword Attack Power": self.pct([10], "colossal_sword"),  # size guessed
    "Improved Attack Power with 3+ Greataxes Equipped": self.pct([1.5], "greataxe"),  # guess: ~10% x 0.15 availability
    "Improved Attack Power with 3+ Colossal Weapons Equipped": self.pct([1.5], "colossal"),
    "Improved Attack Power with 3+ Great Hammers Equipped": self.pct([1.5], "great_hammer"),
    "Improved Skill Attack Power": self.pct([15], "skill"),  # wiki.gg (Will of the Balancers)
    "Improved Critical Hits": self.pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
    "Improved Initial Standard Attack": self.pct([15], "initial"),  # +15% first light attack (wiki.gg)
    "Improved Stance-Breaking when Two-Handing": [4],  # hand-weighted: charged heavies are the stagger tool
    "Improved Stance-Breaking when Wielding Two Armaments": [1],  # hand-weighted: build two-hands
    "Strength": [0, 1.5, 2, 3],  # guess; Str S scaling
        }

    def sustain_table(self):
        return {
    # Self
    # Rally: meta anchor, non-negotiable for melee. Base heals 1.5 bars per fight
    # (50% eHP on its own); +1/+2 heal 25%/35% more. Charged heavies proc it well,
    # Retaliate doesn't.
    "Partial HP Restoration upon Post-Damage Attacks": self.heal([1.5, 1.875, 2.025]),
    "HP Restoration upon Greataxe Attacks": self.heal([0.12]),  # guess: 0.3 bars x 0.4 coverage
    "HP Restoration upon Colossal Weapon Attacks": self.heal([0.06]),  # guess: 0.3 x 0.2
    "HP Restoration upon Great Hammer Attacks": self.heal([0.045]),  # guess: 0.3 x 0.15
    "Defeating enemies near Totem Stela restores HP": self.heal([0.2]),  # guess; buffed 1.03.2
    "Continuous HP Recovery": self.heal([0.25]),  # guess
    "Slowly restore HP for self and nearby allies when HP is low": self.heal([0.3]),  # guess; Raider lives low
    "Improved Flask HP Restoration": self.heal([0.1]),  # +10% of ~1 bar of flask healing
    "HP restored when using medicinal boluses, etc.": self.heal([0.03, 0.05]),  # guess
    "Increased Maximum HP": self.ehp([10]),  # guess: size unsourced
    "Max HP increased for each great enemy defeated at a Great Church.": self.ehp([2.5]),  # guess: ~5% x 0.5 availability
    "Vigor": self.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
    # Team
    "Flask Also Heals Allies": self.team([10]),  # guess
    "Defeating enemies restores HP for allies but not for self": self.team([2.5]),  # guess
    # Defense
    # Enemies hit by Retaliate deal -13% for 13 s; ~0.4 uptime on the target hitting you (guess).
    "[Raider] Hit With Character Skill to Reduce Enemy Attack Power": self.negation([5.2], "all"),
    "Improved Physical Damage Negation": self.negation([8, 10.5, 12], "physical"),  # base guessed
    "Improved Affinity Damage Negation": self.negation([6, 10.5, 12], "affinity"),
    "Improved Damage Negation at Low HP": self.ehp([4]),  # guess: Raider spends more time at low HP
    "Improved Poise & Damage Negation When Knocked Back by Damage": [2],  # hand-weighted
    "Poise": [0, 2, 2.5, 3],  # hand-weighted: trading hits through charged heavies
    "Improved Poise Near Totem Stela": [1],  # hand-weighted; buffed 1.03.2
    "Fire Damage Negation Up": self.negation([10], "fire"),  # guessed
    "Improved Fire Damage Negation": self.negation([10, 15, 16], "fire"),
    "Holy Damage Negation Up": self.negation([10], "holy"),
    "Improved Holy Damage Negation": self.negation([10, 15, 16], "holy"),
    "Lightning Damage Negation Up": self.negation([10], "lightning"),
    "Improved Lightning Damage Negation": self.negation([10, 15, 16], "lightning"),
    "Magic Damage Negation Up": self.negation([10], "magic"),
    "Improved Magic Damage Negation": self.negation([10, 15, 16], "magic"),
    # Stat swaps that cost Vigor
    "[Raider] Improved Arcane, Reduced Vigor": [-2],  # Arcane unused on this build
    "[Raider] Improved Mind and Intelligence, Reduced Vigor and Endurance": [-4],
        }

    def utility_table(self):
        return {
    "Character Skill Cooldown Reduction": [0, 2, 3, 4],  # more Retaliate counters; cooldown unpublished
    "Ultimate Art Auto Charge": [0, 3, 4, 5],  # Totem Stela: AoE + team +15% physical
    "Defeating enemies fills more of the Art gauge": [2, 3],
    "Critical hits fill more of the Art gauge": [1, 1.5],
    "[Raider] Duration of Ultimate Art extended": [2],  # 20 -> 30 s of team buff
    "Items confer effect to all nearby allies": [0.5],
        }

    def hook_effects(self, ctx):
        engine = {f: t for f, t in ctx.tiers.items() if f in ENGINE}
        curses = ctx.curses
        buildup, procs, _ = AILMENTS.procs(curses, engine)
        ramp = 0
        if GAUGE in engine:
            if any(c in BELOW_MAX for c in curses):
                ramp = GAUGE_BELOW_MAX
            elif any(c in ON_HIT_DREGS for c in curses):
                ramp = GAUGE_ON_HIT
            else:
                ramp = GAUGE_NATURAL
            ctx.pcts.append(Pct(0, "damage", "all", ramp))
        regen = 0.0
        if ROT_HEAL in engine:
            regen = ENEMY_ROT_BARS + SELF_ROT_BARS * procs.get("rot", 0)
            ctx.pcts.append(Pct(0, "heal", "self", regen))
        if PR_VICINITY in engine:
            pr = ENEMY_PR_PROCS + procs.get("poison", 0) + procs.get("rot", 0)  # self procs count (unverified)
            ctx.pcts.append(Pct(0, "damage", "all", PR_SIZE * AILMENTS.uptime(pr, 20)))
        cost = sum(PROC_COST[a] * p for a, p in procs.items())
        ctx.bars_extra -= cost
        if ctx.report is not None:
            ctx.report.update(
                buildup={a: round(b) for a, b in buildup.items()},
                procs={a: round(p, 1) for a, p in procs.items()},
                ramp_pct=ramp,
                dregs_regen_bars=round(regen, 2),
                proc_cost_bars=round(cost, 2),
            )

    def requirements(self):
        reqs = {"The Night of Dregs": lambda rs: any(r.id == DREGS for r in rs),
                "no Crossed Legs": lambda rs: not any(r.has(EXCLUDE) for r in rs)}
        if self.params["no_engine"]:
            reqs["no self-buildup curses"] = lambda rs: not any(ENGINE_CURSES & set(r.curses) for r in rs)
        if self.params["min_rally"] >= 0:
            n = self.params["min_rally"]
            reqs[f"rally +{n}"] = lambda rs: rally_tier(rs) >= n
        return reqs

    def vessel_ok(self, normal, deep):
        return "R" in normal or "W" in normal  # a slot for The Night of Dregs (Red)

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        exclude = {r.id for r in relics if r.has(EXCLUDE)}
        if self.params["no_engine"]:  # comparison: Dregs ramp from enemy buildup only
            exclude |= {r.id for r in relics if ENGINE_CURSES & set(r.curses)}
        opts.exclude = frozenset(exclude)
        dregs = [r for r in relics if r.id == DREGS and r.id not in exclude]
        # Rank relics by what they add next to Dregs, so engine curses and resistances
        # make the per-slot cut.
        base = self.score(dregs)
        marginal = {}

        def rank(r):
            if r.id == DREGS:
                return self.solo(r)
            v = marginal.get(r.id)
            if v is None:
                v = marginal[r.id] = self.score([r] + dregs) - base
            return v

        opts.rank = rank
        opts.always = lambda r: r.id == DREGS
        opts.require_normal = (lambda combo: any(r.id == DREGS for r in combo),)
        # Deep triples are ranked with Dregs present, so engine curses get credit.
        opts.context_deep = tuple(dregs)
        if self.params["min_rally"] >= 0:
            # Rally +2 only exists on deep relics, so --min-rally filters the deep side.
            opts.require_deep = (lambda combo: rally_tier(combo) >= self.params["min_rally"],)
        return opts
