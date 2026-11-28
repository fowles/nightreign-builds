"""Ironeye: bow builds (poison, ISA stack, affinity). Tables from the original scripts/ironeye.py.

Damage is modeled as tagged slices of a build profile (bow light attacks, first
shot of a chain, starting bow, elements, Art, skill, crits), and the poison build
adds a poison-uptime engine driven by Marking rate. --build picks the profile.
"""
from scoring import DISQUALIFY, POINTS_PER_PCT, Build, Pct

ELEMENTS = ("fire", "holy", "lightning", "magic")
FIGHT_SECONDS = 150
MARK_COOLDOWN = 10  # s (wiki.gg); the mandatory +1 use banks a 2nd charge but doesn't speed it up
BASE_MARKS = FIGHT_SECONDS / MARK_COOLDOWN

# Per-build damage profile. All guesses.
#   arrows: share of total damage from bow light attacks
#   first:  share of those arrows that are the first light attack in a chain (ISA)
#   start:  share of those arrows fired from the starting bow
#   switch: uptime of `Switching Weapons Boosts Attack Power` (+10% for 10 s after a swap)
#   other_aff: elemental share of arrows from found (non-starting) bows
BUILDS = {
    "poison": dict(arrows=0.70, first=0.2, start=0.7, switch=0.15, other_aff=0.0, ult=0.12, skill=0.10, crit=0.05, melee=0.03),
    "isa": dict(arrows=0.75, first=0.6, start=0.5, switch=0.15, other_aff=0.0, ult=0.12, skill=0.08, crit=0.05, melee=0.0),
    "affinity": dict(arrows=0.70, first=0.2, start=0.6, switch=0.6, other_aff=0.4, ult=0.12, skill=0.10, crit=0.05, melee=0.03),
}
# Arrows count as thrusting counterattacks when they land mid-enemy-attack (confirmed by you).
COUNTER_SHARE = 0.3  # guess: share of arrow damage that lands as a counter hit
COUNTER_HITS = 15  # guess: counter-hit arrows per fight that trigger the counter heal
ART_WINDOW = 0.4  # guess: uptime of the 30 s post-Art window (~2 Single Shots per fight)
ELEMENT_SPLIT = 0.5  # elemental share of an infused starting bow's arrows (guess)
SWITCH_ADD = 4  # default --switch-add: % extra damage while `Switching Weapons Adds an Affinity Attack`
# is up. wiki.gg (summarized, unverified) says +12 flat; on ~300 AR that's ~4% (guess)

# Poison model (poison build only). All guesses unless marked wiki.gg.
POISON_UPTIME = {"weapon": 0.55, "mark": 0.25, "art": 0.15}  # each source alone, at BASE_MARKS
POISON_DOT = 10  # % of your fight damage from poison ticks at 100% uptime
MARK_BURST = 3  # % of your fight damage per heavy-poison burst: 250 + 0.25% max HP (wiki.gg) ~ 310
# on a ~25k HP Deep of Night boss, against ~8-10k damage from you per fight (guess)

ISA = "Improved Initial Standard Attack"
SKILL_USE = "[Ironeye] +1 additional Character Skill use"
HEAVY_POISON = "[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies"
ART_POISON = "[Ironeye] Art Charge Activation Adds Poison Effect"
WEAPON_POISON = "Starting armament inflicts poison"
SWITCH_ADDS = "Switching Weapons Adds an Affinity Attack"
SWITCH_BOOST = "Switching Weapons Boosts Attack Power"
CDR = "Character Skill Cooldown Reduction"
CDR_SIZES = [0, 5, 7.5, 10]  # % shorter cooldown, +1..+3 (wiki.gg)
VS_POISON = "Attack power up when facing poison-afflicted enemy"
VS_POISON_SIZES = [10, 16, 20]  # wiki.gg
POISON_VICINITY = "Poison & Rot in Vicinity Increases Attack Power"  # +12% for 20 s (wiki.gg)
NIGHT_OF_THE_LORD = "R00860"



# Computed per loadout in breakdown(): poison engine, cooldown, conditional buffs.
ENGINE = {HEAVY_POISON, ART_POISON, CDR, VS_POISON, POISON_VICINITY, SWITCH_ADDS}

START_CONFLICT = -4  # per starting-armament affinity beyond the one the build wants (they don't stack)
START_OFF = -1  # a starting-armament affinity on a build that wants none

ARD_AMPLIFY = -1  # per (Taking Damage curse x All Resistances Down) pair: -80 resistance makes them proc more

def poison_model(fams, marks):
    """Poison uptime on the target from the loadout's poison sources."""
    keep = 1.0
    if WEAPON_POISON in fams:
        keep *= 1 - POISON_UPTIME["weapon"]
    if HEAVY_POISON in fams:
        keep *= 1 - min(0.5, POISON_UPTIME["mark"] * marks / BASE_MARKS)
    if ART_POISON in fams:
        keep *= 1 - POISON_UPTIME["art"]
    return 1 - keep




def has(relics, fam):
    return any(r.has(fam) for r in relics)


def isa_copies(relics):
    return sum(1 for r in relics for f, _, _ in r.parsed if f == ISA)


class Config(Build):
    nightfarer = "Ironeye"
    PARAMS = {"build": None, "switch_add": SWITCH_ADD, "min_isa": 0, "no_art_poison": False}
    PARAM_ARGS = {
        "build": {"choices": list(BUILDS), "required": True},
        "switch_add": {"type": float, "help": "affinity: %% damage added by the switch affinity attack"},
        "min_isa": {"help": "minimum Improved Initial Standard Attack copies"},
        "no_art_poison": {"help": "poison: don't require Art Charge poison"},
    }
    search_defaults = {"per_slot": 40, "keep": 800}
    affinity = ELEMENTS
    # Attack buffs: every copy counts, across tiers and duplicates (CLAUDE.md).
    stacking = frozenset({
        "Physical Attack Up",
        "Improved Affinity Attack Power",
        ISA,
        "Improved Bow Attack Power",
        "Improved Attack Power with 3+ Bows Equipped",
        *(f"{e.title()} Attack Power Up" for e in ELEMENTS),
    })
    dormant_ok = {"Bows": 0, "Greatbows": 0}
    curse_penalty = {
        # Single Shot is the revive; disqualifying on poison (see breakdown()).
        "Ultimate Art Charging Impaired": -10,
        "Taking Damage Causes Death Buildup": -5,  # instant kill; ranged takes fewer hits
        "Taking Damage Causes Sleep Buildup": -4,
        "Taking Damage Causes Madness Buildup": -3,
        "Taking Damage Causes Poison Buildup": -2,
        "Taking Damage Causes Rot Buildup": -2,
        "Taking Damage Causes Frost Buildup": -2,
        "Taking Damage Causes Blood Loss Buildup": -2,
        "Poison Buildup When Below Max HP": -1,
        "Rot Buildup When Below Max HP": -1,
        "All Resistances Down": -2.5,
        "Reduced Intelligence and Dexterity": -3,  # Dex A
        "Reduced Dexterity and Faith": -3,
        "Reduced Strength and Intelligence": -0.5,  # Str C, Int D
        "Reduced Faith and Strength": -0.5,
        "Reduced Vigor and Arcane": -2,  # Arc B; HP part in CURSE_MAXHP
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -0.5,
        "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -2,
        "Lower Attack When Below Max HP": -3,
        "Continuous HP Loss": -3,
    }
    curse_maxhp = {"Reduced Vigor and Arcane": -5}  # guess: mirrors Vigor +3

    # name -> (normal colors, deep colors); "W" = any. characters/ironeye.md
    vessels = {
        "Ironeye's Urn": ("YGG", "YGG"),
        "Ironeye's Goblet": ("RBY", "RBY"),
        "Ironeye's Chalice": ("RGW", "RRG"),
        "Soot-Covered Ironeye's Urn": ("BYY", "BYY"),  # unverified
        "Sealed Ironeye's Urn": ("GGY", "BBR"),
        "Decrepit Ironeye's Goblet": ("BBG", "BGG"),  # deep unverified
        "Forgotten Ironeye's Goblet": ("YBR", "YGW"),
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }



    def make_categories(self):
        """category -> family -> tier weights, for one build.

        Stamina effects (incl. Endurance) are deliberately unweighted: nice to have at best.
        Out-of-focus effects are absent (worth 0). Sizes marked "guess" have no source.
        """
        build = self.params["build"]
        p = BUILDS[build]
        damage = {
            "Physical Attack Up": self.pct([4, 5, 6, 10.5, 12], "phys"),  # wiki.gg, post-1.03
            "Attack power increased for each Night Invader defeated": self.pct([20]),  # meta-top
            "Attack power increased for each evergaol prisoner defeated": self.pct([5]),  # guess
            ISA: self.pct([15], "first"),  # wiki.gg; copies stack (confirmed by you)
            "Improved Bow Attack Power": self.pct([6], "bow"),  # guess: nerfed in 1.03.2, no post-nerf number
            "Improved Attack Power with 3+ Bows Equipped": self.pct([4], "bow"),  # guess: ~8% x 0.5 availability
            "Improved Critical Hits": self.pct([18, 23], "crit"),  # wiki.gg
            SWITCH_BOOST: self.pct([10 * p["switch"]]),  # wiki.gg: +10% for 10 s
            "[Ironeye] Extends duration of weak point": self.pct([2]),  # guess: +20% mark uptime x 10%
            # +20% counter damage for 30 s after Single Shot (Vulkk, GameWith); applied to bow
            # slices pre-scaled by counter share and window uptime.
            "[Ironeye] Boosts thrusting counterattacks after executing Art": self.pct([20 * COUNTER_SHARE * ART_WINDOW], "bow"),
            "Dexterity": [0, 1.5, 2, 2.5],  # Dex A
            # Stat swaps: the Dex loss is a bow-damage cut (guesses: Dex -9 ~ -4%, -13 ~ -6%).
            "[Ironeye] Improved Arcane, Reduced Dexterity": self.pct([-4], "bow"),
            "[Ironeye] Improved Vigor and Strength, Reduced Dexterity": self.pct([-6], "bow"),
            WEAPON_POISON: self.pct([-15], "start"),  # wiki.gg: starting weapon -15% damage
        }
        if build == "affinity":
            damage.update({
                "Improved Affinity Attack Power": self.pct([5, 8, 10], "aff"),  # wiki.gg
                "Boosts Attack Power of Added Affinity Attacks": self.pct([10], "added"),  # wiki.gg
                **{f"{e.title()} Attack Power Up": self.pct([4.5, 5.5, 6.5, 10.5, 12], e) for e in ELEMENTS},  # wiki.gg
            })
        if build == "poison":
            damage["Arcane"] = [0, 0.5, 0.75, 1]  # guess: poison buildup on Arcane-scaling bows
        sustain = {
            # Rally (`Partial HP Restoration upon Post-Damage Attacks`) is deliberately absent:
            # it does nothing for a ranged bow build (your call), so it weighs 0.
            "Continuous HP Recovery": self.heal([0.25]),  # guess
            # 2.5% max HP per counter hit (wiki.gg, base tier); +1 guessed at 3%.
            "HP Restoration upon Thrusting Counterattack": self.heal([COUNTER_HITS * 0.025, COUNTER_HITS * 0.03]),
            "Slowly restore HP for self and nearby allies when HP is low": self.heal([0.25]),  # guess
            "Increased Maximum HP": self.ehp([10]),  # guess
            "Max HP increased for each great enemy defeated at a Great Church.": self.ehp([2.5]),  # guess
            "Vigor": self.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
            "[Ironeye] Improved Vigor and Strength, Reduced Dexterity": self.ehp([8]),  # guess: Vigor +5
            "Improved Flask HP Restoration": self.heal([0.1]),
            "HP restored when using medicinal boluses, etc.": self.heal([0.03, 0.05]),  # guess
            "Flask Also Heals Allies": self.team([10]),  # guess
            "Defeating enemies restores HP for allies but not for self": self.team([2.5]),  # guess
            "Improved Physical Damage Negation": self.negation([8, 10.5, 12], "physical"),  # base guessed
            "Improved Affinity Damage Negation": self.negation([6, 10.5, 12], "affinity"),
            "Improved Damage Negation at Low HP": self.ehp([2.5]),  # guess
            "Improved Poise & Damage Negation When Knocked Back by Damage": [1],  # hand-weighted
            "Poise": [0, 1, 1.5, 2],  # hand-weighted: ranged, poise matters less
            **{f"{e.title()} Damage Negation Up": self.negation([10], e) for e in ELEMENTS},
            **{f"Improved {e.title()} Damage Negation": self.negation([10, 15, 16], e) for e in ELEMENTS},
        }
        art = 1.5 if build == "poison" else 1.0  # the charged Art carries 300 poison
        utility = {
            SKILL_USE: [2],  # mandatory; hand-weighted so it shows up in the split
            "[Ironeye] Extends duration of weak point": [0.8],  # allies' share of the mark uptime
            "Ultimate Art Auto Charge": [x * art for x in (0, 3, 4, 5)],
            "Critical hits fill more of the Art gauge": [2 * art, 3 * art],
            "Defeating enemies fills more of the Art gauge": [2 * art, 3 * art],
            "FP Restoration upon Bow Attacks": [1],  # FP for bow skills (Rain of Arrows etc.)
            "Reduced FP Consumption": [0.5],
            "Increased Maximum FP": [0.5],
            "Increased rune acquisition for self and allies": [0.5],
        }
        return {"damage": damage, "sustain": sustain, "utility": utility}



    # ---------------------------------------------------------- engine hooks

    def configure(self):
        build = self.params["build"]
        if build not in BUILDS:
            raise ValueError(f"ironeye: --build must be one of {sorted(BUILDS)}")
        self.p = BUILDS[build]
        self.want = {"poison": "poison", "affinity": "element", "isa": None}[build]  # starting-armament affinity

    def rank_damage(self, size, scope):
        return POINTS_PER_PCT * size * 0.5  # fixed coverage proxy for ranking (slices overlap)

    def slices_for(self, start_element):
        """(share, tags) slices of total damage. `start_element` infuses the starting bow."""
        p = self.p
        out = []
        for first in (True, False):
            f = p["first"] if first else 1 - p["first"]
            for start in (True, False):
                s = p["start"] if start else 1 - p["start"]
                share = p["arrows"] * f * s
                tags = {"bow"} | ({"first"} if first else set()) | ({"start"} if start else set())
                if start and start_element:
                    aff = ELEMENT_SPLIT
                    eltags = {"aff", "added", start_element}
                elif not start and p["other_aff"]:
                    aff = p["other_aff"]
                    eltags = {"aff"}  # random elements from drops
                else:
                    aff, eltags = 0, set()
                if aff:
                    out.append((share * aff, frozenset(tags | eltags)))
                out.append((share * (1 - aff), frozenset(tags | {"phys"})))
        out += [
            (p["ult"], frozenset({"phys", "art"})),
            (p["skill"], frozenset({"phys", "skill"})),
            (p["crit"], frozenset({"phys", "crit"})),
            (p["melee"], frozenset({"phys"})),
        ]
        return out

    def base_slices(self, ctx):
        return ()  # set in hook_effects, once the starting element is known

    def hook_effects(self, ctx):
        build, parts, tiers = self.params["build"], ctx.parts, ctx.tiers
        # Starting-armament affinities don't stack (wiki.gg): keep the one the build wants.
        start_el = None
        distinct = set(ctx.starts)
        if self.want == "element" and distinct & set(ELEMENTS):
            start_el = sorted(distinct & set(ELEMENTS))[0]
            parts["penalties"] += START_CONFLICT * (len(distinct) - 1)
        elif self.want and self.want in distinct:
            parts["penalties"] += START_CONFLICT * (len(distinct) - 1)
        elif distinct and build != "affinity":
            parts["penalties"] += (START_OFF if build == "isa" else START_CONFLICT) * len(distinct)
        if WEAPON_POISON in tiers and start_el:
            # Poison relic on an elemental build: it's not the affinity we keep, so drop its -15%.
            ctx.pcts = [b for b in ctx.pcts if b.scope != "start"]
        slices = self.slices_for(start_el)

        # Engine: Marking rate, poison uptime, conditional buffs.
        cdr = CDR_SIZES[min(tiers[CDR], 3)] if CDR in tiers else 0
        marks = BASE_MARKS / (1 - cdr / 100)
        if cdr:
            ctx.pcts.append(Pct(0, "damage", "skill", 100 * (marks / BASE_MARKS - 1)))
        u = 0.0
        flat = 0.0
        if build == "poison":
            u = poison_model(tiers, marks)
            flat += POISON_DOT * u
            if HEAVY_POISON in tiers:
                flat += MARK_BURST * marks * u
            if VS_POISON in tiers:
                ctx.pcts.append(Pct(0, "damage", "all", VS_POISON_SIZES[min(tiers[VS_POISON], 2)] * u))
            if POISON_VICINITY in tiers:
                ctx.pcts.append(Pct(0, "damage", "all", 12 * u))
        if build == "affinity" and SWITCH_ADDS in tiers:
            # Random-element damage on hits for 10 s after a swap: extra slices, one per element.
            share = self.params["switch_add"] / 100 * self.p["switch"] / len(ELEMENTS)
            slices = slices + [(share, frozenset({"aff", "added", "bow", e})) for e in ELEMENTS]
        ctx.slices = slices
        parts["damage"] += POINTS_PER_PCT * flat
        if ctx.report is not None:
            ctx.report.update(
                marks=round(marks, 1),
                poison_uptime=round(u, 2),
                poison_flat_pct=round(flat, 1),
                start_element=start_el or ("poison" if self.want == "poison" and "poison" in distinct else None),
                isa_copies=isa_copies(ctx.relics),
            )

    def curse_penalty_for(self, curse, n, ctx):
        pen = super().curse_penalty_for(curse, n, ctx)
        if curse == "Ultimate Art Charging Impaired" and self.params["build"] == "poison":
            pen += (DISQUALIFY - self.curse_penalty[curse]) * n  # the charged Art delivers 300 poison
        if curse.startswith("Taking Damage Causes"):
            pen += ARD_AMPLIFY * n * ctx.curses.get("All Resistances Down", 0)
        return pen

    # ---------------------------------------------------------- requirements and search

    def side_requirements(self):
        """(normal, deep, whole) predicate lists."""
        build = self.params["build"]
        normal = [lambda n: has(n, SKILL_USE)]
        deep, whole = [], []
        if build == "poison":
            deep.append(lambda d: has(d, HEAVY_POISON))
            if not self.params["no_art_poison"]:
                # The heavy-poison burst needs an already-poisoned target: the charged Art is the
                # 2nd source the build is built around (your call). Weapon poison is optional.
                whole.append(lambda rs: has(rs, ART_POISON))
        if build == "affinity":
            normal.append(lambda n: any(r.id == NIGHT_OF_THE_LORD for r in n))
        if self.params["min_isa"]:
            whole.append(lambda rs: isa_copies(rs) >= self.params["min_isa"])
        return normal, deep, whole

    def requirements(self):
        build = self.params["build"]
        reqs = {"+1 Character Skill use": lambda rs: has(rs, SKILL_USE)}
        if build == "poison":
            reqs["heavy poison"] = lambda rs: has(rs, HEAVY_POISON)
            if not self.params["no_art_poison"]:
                reqs["Art poison"] = lambda rs: has(rs, ART_POISON)
        if build == "affinity":
            reqs["Night of the Lord"] = lambda rs: any(r.id == NIGHT_OF_THE_LORD for r in rs)
        if self.params["min_isa"]:
            reqs[f"{self.params['min_isa']}+ ISA"] = lambda rs: isa_copies(rs) >= self.params["min_isa"]
        return reqs

    def is_key(self, r):
        """Relics that are always search candidates: requirements, ISA, poison engine, starting armament."""
        fams = {f for f, _, _ in r.parsed}
        return bool(fams & ({SKILL_USE, ISA, SWITCH_ADDS} | ENGINE)) or bool(r.start)

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        n, d, w = self.side_requirements()
        opts.require_normal, opts.require_deep, opts.require_all = tuple(n), tuple(d), tuple(w)
        opts.always = self.is_key
        # Best `keep` triples, plus the most ISA-heavy keep/4: ISA triples score low alone
        # but multiply with each other.
        opts.bucket = lambda combo: 0
        opts.buckets = 1
        opts.also = ((isa_copies, args.keep // 4),)
        return opts

    def summary_flags(self, relics):
        return ""
