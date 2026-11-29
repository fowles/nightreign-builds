"""Revenant: incantation caster, general and one-spell variants. Tables from the original scripts/revenant_incant.py.

Builds (--build):
  - general:    cast whatever incantations the run's seals drop.
  - oflame:     O, Flame! (Giants' Flame, fire) on the Finger Seal.
  - dragonfire: Dragonfire (Dragon Communion, fire) on the Finger Seal.
  - lightning:  Lightning Spear (Dragon Cult, lightning) on the Finger Seal.
  - beast:      Beast Claw (Bestial, physical) on the Finger Seal.
  - holy:       Wrath of Gold (holy, no school on Fextralife's list) on the Finger Seal.

Every variant requires its `Changes compatible armament's incantation to X` relic. Per wiki.gg
it changes the secondary incantation slot and only works on Revenant's initial Finger Seal, so
a different converter on the same loadout fights for that slot and is penalized.

Damage is modeled as disjoint slices of your total damage, each with tags (self, incant, claw,
family, fire, giants, ...); a buff multiplies every slice carrying its tag. Player attack buffs
are assumed not to reach the family slice (unverified). FP limits a caster, so FP effects raise
incantation damage by FP_BINDING of their size; they use the damage formula but are reported
under utility.
"""
import json

from scoring import DISQUALIFY, POINTS_PER_PCT, Build, Pct, family
from scoring.damage import damage_points
from scoring.relics import DB

ELEMENTS = ("fire", "holy", "lightning", "magic")

# Share of total damage per source. All guesses.
SHARES = {"incant": 0.70, "claw": 0.10, "family": 0.20}

# Incantation mix by (element, school) when casting whatever drops. All guesses.
GENERAL_MIX = {
    ("holy", None): 0.25,  # Rejection and other unschooled holy spells
    ("holy", "fundamentalist"): 0.15,
    ("fire", "giants"): 0.12,
    ("fire", "dragon_communion"): 0.12,
    ("fire", "godslayer"): 0.08,
    ("fire", "frenzied"): 0.05,
    ("lightning", "dragon_cult"): 0.15,
    ("phys", "bestial"): 0.08,
}
FIRE_DROPS = {("fire", s): 0.25 for s in ("giants", "dragon_communion", "godslayer", "frenzied")}

CONVERTER = "Changes compatible armament's incantation to {} at start of expedition"
CONVERTED_SHARE = 0.6  # guess: share of incantation damage from the converted spell
# name -> converted spell, its (element, school), share of the remaining casts that are
# on-element drops (guess: fire seals are common, Bestial ones rare), and those drops' mix.
BUILDS = {
    "general": None,
    "oflame": ("O, Flame!", ("fire", "giants"), 0.7, FIRE_DROPS),
    "dragonfire": ("Dragonfire", ("fire", "dragon_communion"), 0.7, FIRE_DROPS),
    "lightning": ("Lightning Spear", ("lightning", "dragon_cult"), 0.5, {("lightning", "dragon_cult"): 1.0}),
    "beast": ("Beast Claw", ("phys", "bestial"), 0.3, {("phys", "bestial"): 1.0}),
    "holy": ("Wrath of Gold", ("holy", None), 0.6, {("holy", None): 0.5, ("holy", "fundamentalist"): 0.5}),
}
# Wrath of Gold has no school buff, but Fundamentalist still boosts this build's holy drops.
FOCUS_SCHOOL = {"holy": "fundamentalist"}
SCHOOL_EFFECT = {
    "fundamentalist": "Improved Fundamentalist Incantations",
    "giants": "Improved Giants' Flame Incantations",
    "dragon_communion": "Improved Dragon Communion Incantations",
    "godslayer": "Improved Godslayer Incantations",
    "frenzied": "Improved Frenzied Flame Incantations",
    "dragon_cult": "Improved Dragon Cult Incantations",
    "bestial": "Improved Bestial Incantations",
}
INVENTORY = {
    "fire": ("Fire Attack Power Up", "giants", "dragon_communion", "godslayer", "frenzied"),
    "lightning": ("Lightning Attack Power Up", "dragon_cult"),
    "beast claw": ("Physical Attack Up", "bestial"),
    "holy": ("Holy Attack Power Up", "fundamentalist"),
}

FP_BINDING = 0.4  # guess: +1% FP adds +0.4% incantation damage; other casts are limited by time, not FP
RALLY = "Partial HP Restoration upon Post-Damage Attacks"
RALLY_FACTOR = 0.25  # guess: rally on claw hits only; whether spells trigger it is unverified



CONVERTER_CONFLICT = -3  # per other spell fighting for the secondary incantation slot
GENERAL_CONVERTER = 0.5  # hand-weighted: general build, a guaranteed spell beats Rejection

ARD_AMPLIFY = -1  # per (Taking Damage curse x All Resistances Down) pair
FOCUS_PER_SLOT = 15



def spell_tags(element, school):
    tags = {"self", "incant", element}
    if school:
        tags.add(school)
    if element in ELEMENTS:
        tags.add("aff")
    return frozenset(tags)




def focus_copies(relics, build):
    """On-focus attack buffs carried: (element or physical copies, school copies, generic incantation copies)."""
    spec = BUILDS[build]
    if not spec:
        element, school = None, None
    else:
        element, school = spec[1]
        school = FOCUS_SCHOOL.get(build, school)
    el = "Physical Attack Up" if element == "phys" else element and f"{element.title()} Attack Power Up"
    counts = [0, 0, 0]
    for r in relics:
        for f, _, _ in r.parsed:
            counts[0] += f == el
            counts[1] += f == SCHOOL_EFFECT.get(school)
            counts[2] += f == "Improved Incantations"
    return counts


def focus_count(relics, build):
    """Copies of the buffs this build exists for: element and school, or Improved Incantations on general."""
    el, school, generic = focus_copies(relics, build)
    return el + school if BUILDS[build] else generic




def inventory():
    """Per focus: copies owned of its element and school buffs, and its converters, by color and kind."""
    data = json.loads(DB.read_text())
    active = [r["relic"] for r in data["relics"] if r["status"] == "active"]

    def show(label, match):
        rows = {}
        for r in active:
            if any(match(family(e["text"])[0]) for e in r["effects"]):
                key = (r["kind"], r["color"][0])
                rows[key] = rows.get(key, 0) + 1
        print(f"  {label}: {sum(rows.values())} relics  " + " ".join(f"{k}/{c}:{v}" for (k, c), v in sorted(rows.items())))

    for name, (element, *schools) in INVENTORY.items():
        print(f"== {name}")
        show(element, lambda f, e=element: f == e)
        for s in schools:
            show(SCHOOL_EFFECT[s], lambda f, e=SCHOOL_EFFECT[s]: f == e)
    print("== converters")
    for spell in ("O, Flame!", "Dragonfire", "Lightning Spear", "Beast Claw", "Wrath of Gold"):
        show(spell, lambda f, e=CONVERTER.format(spell): f == e)
    print("== general")
    show("Improved Incantations", lambda f: f == "Improved Incantations")




def converters(relic):
    return [text for _, _, text in relic.parsed if text.startswith("Changes compatible armament's incantation")]


class Config(Build):
    nightfarer = "Revenant"
    PARAMS = {"build": None, "rally": RALLY_FACTOR, "min_focus": 0, "inventory": False}
    PARAM_ARGS = {
        "build": {"choices": list(BUILDS)},
        "rally": {"type": float, "help": "share of the melee rally anchor this build gets"},
        "min_focus": {"help": "minimum focus copies (see focus_count)"},
        "inventory": {"help": "count on-focus relics and exit"},
    }
    search_defaults = {"per_slot": 30, "keep": 300}
    affinity = ELEMENTS
    rally = RALLY
    # Attack buffs: every copy counts, across tiers and duplicates (CLAUDE.md).
    stacking = frozenset({
        "Physical Attack Up",
        "Improved Affinity Attack Power",
        "Improved Incantations",
        "Improved Claw Attack Power",
        "Improved Attack Power with 3+ Claws Equipped",
        *SCHOOL_EFFECT.values(),
        *(f"{e.title()} Attack Power Up" for e in ELEMENTS),
    })

    dormant_ok = {"Sacred Seals": 0, "Claws": 0}
    curse_penalty = {
        "Ultimate Art Charging Impaired": DISQUALIFY,  # Immortal March is her core (characters/revenant.md)
        "Taking Damage Causes Death Buildup": -12,  # instant kill; still avoided on a backline caster
        "Taking Damage Causes Sleep Buildup": -10,
        "Taking Damage Causes Madness Buildup": -4,  # Madness also drains FP
        "Taking Damage Causes Poison Buildup": -3,
        "Taking Damage Causes Rot Buildup": -3,
        "Taking Damage Causes Frost Buildup": -3,
        "Taking Damage Causes Blood Loss Buildup": -3,
        "Poison Buildup When Below Max HP": -1.5,
        "Rot Buildup When Below Max HP": -1.5,
        "All Resistances Down": -2.5,
        "Reduced Dexterity and Faith": -6,  # Faith S
        "Reduced Faith and Strength": -6,
        "Reduced Intelligence and Dexterity": -0.5,  # neither stat is used
        "Reduced Strength and Intelligence": -0.5,
        "Reduced Vigor and Arcane": -0.5,  # Arcane is free; HP part in CURSE_MAXHP
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -1,
        "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -2,
        "Lower Attack When Below Max HP": -4,  # bad with `Expend own HP`, which keeps you below max
        "Continuous HP Loss": -3,
    }
    curse_maxhp = {"Reduced Vigor and Arcane": -5}  # guess: mirrors Vigor +3
    # name -> (normal colors, deep colors); "W" = any. characters/revenant.md
    vessels = {
        "Revenant's Urn": ("BBY", "BBY"),
        "Revenant's Goblet": ("RRG", "RRG"),
        "Revenant's Chalice": ("BGW", "BYG"),
        "Soot-Covered Revenant's Urn": ("RYY", "RYY"),
        "Sealed Revenant's Urn": ("YBB", "GGR"),
        "Decrepit Revenant's Goblet": ("RRY", "RRY"),  # unverified
        "Forgotten Revenant's Goblet": ("GRR", "YGW"),
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }




    def make_categories(self):
        """category -> family -> tier weights.

        Stamina (incl. Endurance) is deliberately unweighted. Out-of-focus effects are absent (worth 0).
        Conditional attack buffs (vicinity, vs. status) are 0: the build applies no status.
        """
        rally = self.params["rally"]
        damage = {
            "Attack power increased for each Night Invader defeated": self.pct([20], "self"),  # meta-top
            "Attack power increased for each evergaol prisoner defeated": self.pct([5], "self"),  # guess
            "Taking attacks improves attack power": self.pct([2], "self"),  # guess: ~10% x 0.2 uptime from the backline
            "Physical Attack Up": self.pct([4, 5, 6, 10.5, 12], "phys"),  # wiki.gg, post-1.03
            **{f"{e.title()} Attack Power Up": self.pct([4.5, 5.5, 6.5, 10.5, 12], e) for e in ELEMENTS},  # wiki.gg
            "Improved Affinity Attack Power": self.pct([5, 8, 10], "aff"),  # wiki.gg
            "Improved Incantations": self.pct([6, 8, 10], "incant"),  # base from Millenium guide; +1/+2 guessed
            **{fam: self.pct([12], school) for school, fam in SCHOOL_EFFECT.items()},  # wiki.gg, Fextralife
            "Improved Claw Attack Power": self.pct([10], "claw"),  # guess, like other weapon classes
            "Improved Attack Power with 3+ Claws Equipped": self.pct([1.5], "claw"),  # guess: ~10% x 0.15 availability
            "Faith": self.pct([0, 1.5, 2.5, 4], "self"),  # guess: Faith S
            "[Revenant] Strengthens family and allies when Ultimate Art is activated": self.pct([6.25], "family"),  # +25% x 0.25 uptime
            "[Revenant] Power up while fighting alongside family": self.pct([8], "self"),  # Frederick +10% x 0.8 uptime; other spirits differ
            "[Revenant] Trigger ghostflame explosion during Ultimate Art activation": [0.5],  # hand-weighted: base 20 magic damage looks low
            "[Revenant] Improved Strength, Reduced Faith": self.pct([-8], "self"),  # guess: Faith -6 on a Faith caster
        }
        sustain = {
            RALLY: self.heal([1.5 * rally, 1.875 * rally, 2.025 * rally]),  # CLAUDE.md anchor x rally factor
            "Continuous HP Recovery": self.heal([0.25]),  # guess
            "Slowly restore HP for self and nearby allies when HP is low": self.heal([0.25]),  # guess
            "Improved Flask HP Restoration": self.heal([0.1]),
            "HP restored when using medicinal boluses, etc.": self.heal([0.03, 0.05]),  # guess
            "Increased Maximum HP": self.ehp([10]),  # guess
            "Max HP increased for each great enemy defeated at a Great Church.": self.ehp([2.5]),  # guess
            "Vigor": self.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier; she has only 780 HP
            "[Revenant] Improved Vigor and Endurance, Reduced Mind": self.ehp([8]),  # guess: Vigor +5
            "Improved Damage Negation at Low HP": self.ehp([2.5]),  # guess
            "[Revenant] Expend own HP to fully heal nearby allies when activating Art": self.team([7.5]),  # guess, net of halving your HP
            "Flask Also Heals Allies": self.team([10]),  # guess
            "Defeating enemies restores HP for allies but not for self": self.team([2.5]),  # guess
            "Improved Physical Damage Negation": self.negation([8, 10.5, 12], "physical"),  # base guessed
            "Improved Affinity Damage Negation": self.negation([6, 10.5, 12], "affinity"),
            **{f"{e.title()} Damage Negation Up": self.negation([10], e) for e in ELEMENTS},
            **{f"Improved {e.title()} Damage Negation": self.negation([10, 15, 16], e) for e in ELEMENTS},
            "Poise": [0, 1, 1.5, 2],  # hand-weighted: holds a cast through chip hits
            "Improved Poise & Damage Negation When Knocked Back by Damage": [1],  # hand-weighted
        }
        utility = {
            "[Revenant] Strengthens family and allies when Ultimate Art is activated": [3],  # hand-weighted: allies' +25% x 0.3 uptime
            "Ultimate Art Auto Charge": [0, 4, 5, 6],  # hand-weighted: Immortal March is her core
            "Defeating enemies fills more of the Art gauge": [3, 4],
            "Critical hits fill more of the Art gauge": [1, 1.5],
            "Items confer effect to all nearby allies": [0.5],
            "Increased rune acquisition for self and allies": [0.5],
            # FP: raises incantation damage by FP_BINDING of the size below. Sizes are % more casts.
            "Increased Maximum FP": self.fp([15]),  # wiki.gg summary (unverified)
            "Reduced FP Consumption": self.fp([8.7, 14.9, 19]),  # -8/-13/-16% FP (wiki.gg summary, unverified)
            "[Revenant] Increased Max FP upon Ability Activation": self.fp([20]),  # guess: ~30 ghosts by the last boss, cap +51%
            "Continuous FP Recovery": self.fp([25]),  # guess
            "Max FP Up with 3+ Sacred Seals Equipped": self.fp([6]),  # guess: ~30% x 0.2 availability
            "Max FP increased for each Sorcerer's Rise unlocked": self.fp([8]),  # +18% per rise (wiki.gg) x ~0.45 for the detour
            "FP Restoration upon Claw Attacks": self.fp([5]),  # guess: claws are a small share
            "FP Restoration upon Successive Attacks": self.fp([5]),  # guess
            "Madness Continually Recovers FP": self.fp([2]),  # guess: rarely mad
            "Mind": self.fp([0, 4, 7, 10]),  # guess: Mind A
            "[Revenant] Improved Vigor and Endurance, Reduced Mind": self.fp([-25]),  # guess: Mind -11
        }
        return {"damage": damage, "sustain": sustain, "utility": utility}



    # ---------------------------------------------------------- engine hooks

    def configure(self):
        build = self.params["build"]
        if build is not None and build not in BUILDS:
            raise ValueError(f"revenant_incant: --build must be one of {sorted(BUILDS)}")
        self.spec = BUILDS.get(build)
        self.want = self.spec and CONVERTER.format(self.spec[0])

    def rank_damage(self, size, scope):
        return POINTS_PER_PCT * size * 0.5  # fixed coverage proxy for ranking (slices overlap)

    def fp(self, sizes):
        """Tier weights for an FP effect of `sizes` percent, as incantation damage."""
        return [Pct(POINTS_PER_PCT * s * FP_BINDING * SHARES["incant"], "fp", "incant", s * FP_BINDING) for s in sizes]

    def base_slices(self, ctx):
        if self._slices is None:
            mix = dict(GENERAL_MIX)
            if self.spec:
                _, spell, on_element, drops = self.spec
                rest = 1 - CONVERTED_SHARE
                mix = {k: v * rest * (1 - on_element) for k, v in GENERAL_MIX.items()}
                for k, v in drops.items():
                    mix[k] = mix.get(k, 0) + v * rest * on_element
                mix[spell] = mix.get(spell, 0) + CONVERTED_SHARE
            out = [(SHARES["incant"] * share, spell_tags(*k)) for k, share in mix.items()]
            out.append((SHARES["claw"], frozenset({"self", "claw", "phys"})))  # physical is unverified
            out.append((SHARES["family"], frozenset({"family"})))
            self._slices = tuple(out)
        return self._slices

    def hook_effects(self, ctx):
        parts = ctx.parts
        convs = {c for r in ctx.relics for c in converters(r)}
        if self.want:
            parts["penalties"] += CONVERTER_CONFLICT * len(convs - {self.want})
        elif convs:
            parts["utility"] += GENERAL_CONVERTER
            parts["penalties"] += CONVERTER_CONFLICT * (len(convs) - 1)
        fps = [b for b in ctx.pcts if b.kind == "fp"]
        if fps:
            # FP raises incantation damage; reported under utility, not damage.
            dmg = [b for b in ctx.pcts if b.kind == "damage"]
            parts["utility"] += damage_points(dmg + fps, ctx.slices) - damage_points(dmg, ctx.slices)

    def curse_penalty_for(self, curse, n, ctx):
        pen = super().curse_penalty_for(curse, n, ctx)
        if curse.startswith("Taking Damage Causes"):
            pen += ARD_AMPLIFY * n * ctx.curses.get("All Resistances Down", 0)
        return pen

    # ---------------------------------------------------------- requirements, search, CLI

    def run_special(self, args):
        if self.params["inventory"]:
            inventory()
            return True
        if self.params["build"] is None:
            raise SystemExit("revenant_incant: --build or --inventory is required")
        return False

    def requirements(self):
        reqs = {}
        if self.want:
            reqs["converter"] = lambda rs: any(self.want in converters(r) for r in rs)
        if self.params["min_focus"]:
            n = self.params["min_focus"]
            reqs[f"{n}+ focus copies"] = lambda rs: focus_count(rs, self.params["build"]) >= n
        return reqs

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        build = self.params["build"]

        def extra(rest):
            # Up to FOCUS_PER_SLOT on-focus relics past the cut (attack buffs multiply each
            # other but score low alone), plus the required converter.
            focus = [r for r in rest if focus_count([r], build)][:FOCUS_PER_SLOT]
            ids = {r.id for r in focus}
            return focus + [r for r in rest if self.want and self.want in converters(r) and r.id not in ids]

        opts.extra = extra
        opts.bucket = lambda combo: (self.has_rally(combo), min(2, focus_count(combo, build)))
        opts.buckets = 4
        if self.want:
            # Converters are all on standard relics, so the requirement is checked on the normal side.
            opts.require_normal = (lambda n: any(self.want in converters(r) for r in n),)
        if self.params["min_focus"]:
            opts.require_all = (lambda rs: focus_count(rs, build) >= self.params["min_focus"],)
        return opts

    def summary_flags(self, relics):
        el, sch, gen = focus_copies(relics, self.params["build"])
        return f"focus copies: element {el}, school {sch}, Improved Incantations {gen}"
