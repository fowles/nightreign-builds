"""Executor: the sleep-curse engine. Tables from the original scripts/executor_sleep.py.

The build deliberately takes `Taking Damage Causes Sleep Buildup` and
`All Resistances Down` curses. Sleep procs Tenacity (+20% attack, 20 s)
immediately, and `[Executor] Slowly Restore HP upon Ability Activation` adds a
stacking 30 s regen on every Tenacity trigger (wiki.gg). More engine curses ->
more procs -> more Tenacity uptime and more regen stacks.

Hard requirements on the deep side:
  - the `[Executor] Slowly Restore HP upon Ability Activation` effect
  - at least one `Taking Damage Causes Sleep Buildup` curse
  - at least --min-engine engine curses (Sleep + All Resistances Down)

The ailment model (scoring/ailments.py): every hit adds buildup per `Taking Damage
Causes X Buildup` copy; each All Resistances Down is -80 to every resistance; procs
per fight = buildup / resistance, capped by an immunity cycle. Every proc triggers
Tenacity and a regen stack, up to MAX_TRIGGERS per fight. Tenacity is innate, so
only its gain over the curse-free baseline is scored. Non-sleep procs cost HP
(negative heal bars in the eHP product, reported as penalties); sleep procs cost
SLEEP_COST points each.
"""
from scoring import DISQUALIFY, Build, Pct
from scoring.ailments import AilmentModel

AILMENTS = AilmentModel(
    fight_seconds=150,
    hits_taken=25,  # this build trades hits, it doesn't deflect everything
    below_uptime=0.6,  # share of the fight at 85% HP or lower
    base_resist=300,  # Executor's resistance to each ailment, late run (guess)
    resist_down=80,  # per All Resistances Down (wiki.gg)
    resist_floor=40,  # resistance can't drop below this (guess)
    proc_cycle={"sleep": 15, "other": 20},  # seconds per proc + immunity (guess)
    natural_buildup=300,  # enemy-inflicted buildup per fight, mixed ailments (guess: 1 proc at base resist)
)
NATURAL_COST = 0.08  # max-HP bars lost per enemy-inflicted proc (guess)
ALLY_SLEEP_PROCS = 0.5  # sleeps near you per fight not caused by your curse (guess)
TENACITY = 20  # % attack for 20 s per trigger (wiki.gg)
SLEEP_COST = 0.75  # points per sleep proc: a few helpless seconds (hand-weighted, unverified)
MAX_HP = 1200  # for the flat "+3 HP/s" part of the regen (guess)
REGEN_PER_PROC = (0.0027 + 3 / MAX_HP) * 30  # max-HP bars per stack (wiki.gg formula)
MAX_TRIGGERS = 10  # triggers that count per fight; overlapping procs refresh rather than add (guess)
# Max-HP bars lost per proc (guess): DoT, burst, frost's damage-taken debuff, madness's FP burn.
PROC_COST = {"poison": 0.2, "rot": 0.3, "blood": 0.2, "frost": 0.25, "madness": 0.3, "sleep": 0}

SLEEP = "Taking Damage Causes Sleep Buildup"
ARD = "All Resistances Down"
REGEN = "[Executor] Slowly Restore HP upon Ability Activation"
SLEEP_VICINITY_FAM = "Sleep in Vicinity Improves Attack Power"
GAUGE = "Status Ailment Gauges Slowly Increase Attack Power"
SKILL_NEGATION = "[Executor] Character Skill Boosts Attack but Lowers Damage Negation While Attacking"
# Scored per loadout from the ailment model.
ENGINE = {REGEN, SLEEP_VICINITY_FAM, GAUGE, *(f"Improved {a} Resistance" for a in ("Sleep", "Poison", "Rot", "Blood Loss", "Frost", "Madness", "Death Blight"))}
SLEEP_VICINITY = [16, 20]  # +16/+20% for 20 s on any nearby sleep (wiki.gg)
AILMENT_GAUGE = 16  # guess: average stacks over a fight with constant buildup (x4%)
SKILL_NEGATION_COST = -4  # hand-weighted: -40% negation for 5 s after Cursed Sword attacks


def engine_count(relics):
    return sum(r.curses.count(SLEEP) + r.curses.count(ARD) for r in relics)


class Config(Build):
    nightfarer = "Executor"
    PARAMS = {"min_engine": 1}
    PARAM_ARGS = {"min_engine": {"help": "minimum Sleep + All Resistances Down curses"}}
    search_defaults = {"per_slot": 60, "keep": 1500}
    dup_curse_exempt = frozenset({SLEEP, ARD})

    coverage = {
        "all": 1.0,
        "katana": 0.6,  # guess: regular bleed katana (the Cursed Sword gets no katana bonuses)
        "cursed": 0.3,  # guess: Cursed Sword arts and unlocked attacks
        "crit": 0.08,  # guess: ripostes/backstabs after stance breaks
        "roar": 0.03,  # guess: Beast roar attacks
    }

    incoming = {"physical": 0.6, "fire": 0.1, "holy": 0.1, "lightning": 0.1, "magic": 0.1}

    stacking = frozenset({
        "Physical Attack Up",
        "Improved Katana Attack Power",
        "Improved Attack Power with 3+ Katana Equipped",
        "Improved Melee Attack Power",
        "Improved Skill Attack Power",
    })

    dormant_ok = {"Katana": 0}

    curse_penalty = {
        "Ultimate Art Charging Impaired": DISQUALIFY,  # Beast is the panic heal
        "Taking Damage Causes Death Buildup": DISQUALIFY,  # instant kill, and ARD makes it fill fast
        SLEEP: 0,  # costed per proc (SLEEP_COST)
        ARD: -1,  # costed through the ailment model; -1 for ailments it lets enemies land
        "Taking Damage Causes Poison Buildup": -2,  # plus HP per proc in the ailment model
        "Taking Damage Causes Rot Buildup": -2,
        "Taking Damage Causes Frost Buildup": -2,
        "Taking Damage Causes Blood Loss Buildup": -2,
        "Taking Damage Causes Madness Buildup": -4,  # also drains FP
        "Poison Buildup When Below Max HP": -1,
        "Rot Buildup When Below Max HP": -1,
        "Reduced Intelligence and Dexterity": -3,  # Dex S
        "Reduced Dexterity and Faith": -3,
        "Reduced Strength and Intelligence": -0.5,
        "Reduced Faith and Strength": -0.5,
        "Reduced Vigor and Arcane": -1.5,  # Arcane drives bleed; HP part in curse_maxhp
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -0.5,
        "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -2,
        "Lower Attack When Below Max HP": -3,  # -8.5% at <= 85% HP, which this build often is
        "Continuous HP Loss": -3,
    }

    curse_maxhp = {"Reduced Vigor and Arcane": -5}  # guess: mirrors Vigor +3

    # name -> (normal colors, deep colors); "W" = any. characters/executor.md
    VESSELS = {
        "Executor's Urn": ("RYY", "RYY"),
        "Executor's Goblet": ("RBG", "RBG"),
        "Executor's Chalice": ("BYW", "YYG"),
        "Soot-Covered Executor's Urn": ("RRB", "RRB"),
        "Sealed Executor's Urn": ("YYR", "GGB"),
        "Decrepit Executor's Goblet": ("RRY", "RRY"),  # unverified, single source
        "Forgotten Executor's Goblet": ("GBR", "YGW"),  # verified in game
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }

    vessels = {
        "Executor's Urn": ("RYY", "RYY"),
        "Executor's Goblet": ("RBG", "RBG"),
        "Executor's Chalice": ("BYW", "YYG"),
        "Soot-Covered Executor's Urn": ("RRB", "RRB"),
        "Sealed Executor's Urn": ("YYR", "GGB"),
        "Decrepit Executor's Goblet": ("RRY", "RRY"),  # unverified, single source
        "Forgotten Executor's Goblet": ("GBR", "YGW"),  # verified in game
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
    "Attack power increased for each evergaol prisoner defeated": self.pct([5]),  # guess
    "Improved Katana Attack Power": self.pct([10], "katana"),  # size guessed
    "Improved Attack Power with 3+ Katana Equipped": self.pct([5], "katana"),  # guess incl. availability
    "Improved Melee Attack Power": self.pct([5]),  # wiki.gg (Will of the Balancers)
    "Improved Skill Attack Power": self.pct([15], "cursed"),  # applies to Cursed Sword arts since 1.03.2
    "Improved Critical Hits": self.pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
    "[Executor] Character Skill Boosts Attack but Lowers Damage Negation While Attacking": self.pct([28], "cursed"),  # 35% x 0.8 uptime; negation cost in sustain
    "Taking attacks improves attack power": self.pct([5]),  # guess: ~10% x 0.5 uptime on a build that takes hits
    "Successive Attacks Boost Attack Power": self.pct([4]),  # guess
    "Improved Initial Standard Attack": self.pct([2]),  # guess
    "Improved Roar & Breath Attacks": self.pct([15], "roar"),  # guess
    "Attacks Inflict Rot when Damage is Taken": self.pct([4]),  # guess: enemy rot ticks after you get hit
    "Dexterity": [0, 1.5, 2, 2.5],  # Dex S
    "Arcane": [0, 1, 1.5, 2],  # Arcane S (bleed)
    "Changes compatible armament's skill to Seppuku at start of expedition": [1],
        }

    def sustain_table(self):
        return {
    # Rally: meta anchor, non-negotiable for melee.
    "Partial HP Restoration upon Post-Damage Attacks": self.heal([1.5, 1.875, 2.025]),
    "[Executor] Roaring restores HP while Art is active": self.heal([0.3]),  # guess: ~2 roars x 15% per fight
    "[Executor] While Character Skill is active, unlocking use of cursed sword restores HP": self.heal([0.3]),  # guess: ~4 unlocks x (5% + 100)
    "HP Recovery From Successful Guarding": self.heal([0.3]),  # guess: deflects count as guards
    "HP Restoration upon Katana Attacks": self.heal([0.3]),  # guess
    "HP Restoration upon Thrusting Counterattack": self.heal([0.15, 0.2]),  # guess
    "Rot in Vicinity Causes Continuous HP Recovery": self.heal([0.2]),  # guess: ~1 enemy rot x (0.15% + 15)/s x 15 s
    "Continuous HP Recovery": self.heal([0.25]),  # guess
    "Slowly restore HP for self and nearby allies when HP is low": self.heal([0.25]),  # guess
    "Increased Maximum HP": self.ehp([10]),  # guess
    "Max HP increased for each great enemy defeated at a Great Church.": self.ehp([2.5]),  # guess
    "Vigor": self.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
    "Improved Flask HP Restoration": self.heal([0.1]),
    "HP restored when using medicinal boluses, etc.": self.heal([0.03, 0.05]),  # guess
    "Flask Also Heals Allies": self.team([10]),  # guess
    "Defeating enemies restores HP for allies but not for self": self.team([2.5]),  # guess
    "Improved Physical Damage Negation": self.negation([8, 10.5, 12], "physical"),  # base guessed
    "Improved Affinity Damage Negation": self.negation([6, 10.5, 12], "affinity"),
    "Improved Damage Negation at Low HP": self.ehp([2.5]),  # guess
    "Improved Poise & Damage Negation When Knocked Back by Damage": [1.5],  # hand-weighted
    "Poise": [0, 1.5, 2, 2.5],  # hand-weighted
    "Fire Damage Negation Up": self.negation([10], "fire"),
    "Improved Fire Damage Negation": self.negation([10, 15, 16], "fire"),
    "Holy Damage Negation Up": self.negation([10], "holy"),
    "Improved Holy Damage Negation": self.negation([10, 15, 16], "holy"),
    "Lightning Damage Negation Up": self.negation([10], "lightning"),
    "Improved Lightning Damage Negation": self.negation([10, 15, 16], "lightning"),
    "Magic Damage Negation Up": self.negation([10], "magic"),
    "Improved Magic Damage Negation": self.negation([10, 15, 16], "magic"),
    "[Executor] Improved Dexterity and Arcane, Reduced Vigor": [0],  # +damage, -HP: a wash on a hit-trading build
    # Pure HP: Vigor +5, sized up to 12% max HP from play experience (a linear
    # read of the Vigor tiers below would say ~8%). The Arcane -13 bleed loss is
    # ignored because the sleep engine carries damage.
    "[Executor] Improved Vigor and Endurance, Reduced Arcane": self.ehp([12]),
        }

    def utility_table(self):
        return {
    "Ultimate Art Auto Charge": [0, 3, 4, 5],
    "Critical hits fill more of the Art gauge": [2, 3],
    "Defeating enemies fills more of the Art gauge": [2, 3],
    "Successful guarding fills more of the Art gauge": [2, 3],
        }

    def hook_effects(self, ctx):
        parts, tiers = ctx.parts, ctx.tiers
        if any(fam == SKILL_NEGATION for fam, _ in ctx.best):
            parts["sustain"] += SKILL_NEGATION_COST
        engine = {f: t for f, t in tiers.items() if f in ENGINE}
        _, procs, natural = AILMENTS.procs(ctx.curses, engine)
        _, _, natural0 = AILMENTS.procs({}, {})
        total = min(MAX_TRIGGERS, sum(procs.values()) + natural)
        tenacity = (1 + TENACITY / 100 * AILMENTS.uptime(total)) / (1 + TENACITY / 100 * AILMENTS.uptime(natural0)) - 1
        ctx.pcts.append(Pct(0, "damage", "all", 100 * tenacity))
        if SLEEP_VICINITY_FAM in engine:
            size = SLEEP_VICINITY[min(engine[SLEEP_VICINITY_FAM], 1)]
            ctx.pcts.append(Pct(0, "damage", "all", size * AILMENTS.uptime(procs.get("sleep", 0) + ALLY_SLEEP_PROCS)))
        if GAUGE in engine:
            ctx.pcts.append(Pct(0, "damage", "all", AILMENT_GAUGE * (1 if procs else 0.3)))
        regen = REGEN_PER_PROC * total if REGEN in engine else 0.0
        if regen:
            ctx.pcts.append(Pct(0, "heal", "self", regen))
        cost = sum(PROC_COST.get(a, 0) * p for a, p in procs.items()) + NATURAL_COST * (natural - natural0)
        ctx.bars_extra -= cost
        parts["penalties"] -= SLEEP_COST * procs.get("sleep", 0)
        if ctx.report is not None:
            ctx.report.update(
                sleep=ctx.curses.get(SLEEP, 0),
                ard=ctx.curses.get(ARD, 0),
                procs={a: round(p, 1) for a, p in procs.items()},
                natural=round(natural, 1),
                tenacity_uptime=round(AILMENTS.uptime(total), 2),
                tenacity_gain_pct=round(100 * tenacity, 1),
                regen_bars=round(regen, 2),
                hp_lost_bars=round(cost, 2),
            )

    def engine_ok(self, deep):
        """Hard requirements on the deep side: regen, a Sleep curse, enough engine curses."""
        return (
            any(r.has(REGEN) for r in deep)
            and any(SLEEP in r.curses for r in deep)
            and engine_count(deep) >= self.params["min_engine"]
        )

    def requirements(self):
        n = self.params["min_engine"]
        return {
            "regen": lambda rs: any(r.has(REGEN) for r in rs),
            "sleep curse": lambda rs: any(SLEEP in r.curses for r in rs),
            f"{n}+ engine curses": lambda rs: engine_count(rs) >= n,
        }

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        # Engine relics are always candidates, whatever their solo score.
        opts.always = lambda r: r.has(REGEN) or SLEEP in r.curses or ARD in r.curses
        opts.require_deep = (self.engine_ok,)
        return opts

    def summary_flags(self, relics):
        return f"engine {engine_count(relics)}" + ("" if self.has_rally(relics) else "  NO RALLY")
