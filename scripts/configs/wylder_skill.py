"""Wylder: skill use, with a required base set. Tables from the original scripts/wylder_skill.py.

The Wylder's Earring (two Claw Shots), The Will of the Balancers and The Will of
Balance fill all three normal slots. Wylder opens with Claw Shot and spends most
of his damage budget on weapon skills, which both Wills boost. The base set is
Red, Blue, Red, so only vessels with normal slots R R B can hold it. Only the
three deep slots are searched, exhaustively by default.
"""
from configs.raider_charged import Config as RaiderCharged
from scoring import DISQUALIFY, Build, load_relics
from scoring.search import seat

BASE_IDS = ("R01921", "R00926", "R00805")  # Earring, Will of Balance, Will of the Balancers
BLOOD_LOSS = "[Wylder] Character Skill inflicts Blood Loss"
DROPPED_HEALS = ("HP Restoration upon Greataxe Attacks", "HP Restoration upon Colossal Weapon Attacks",
                 "HP Restoration upon Great Hammer Attacks")


class Config(Build):
    nightfarer = "Wylder"
    PARAMS = {"skill_share": 0.4, "bleed": 15.0, "no_rally": False, "need_bleed": False}
    PARAM_ARGS = {
        "skill_share": {"help": "share of damage from weapon skills"},
        "bleed": {"help": "damage %% credited to Claw Shot Blood Loss"},
        "no_rally": {"help": "exclude every rally relic"},
        "need_bleed": {"help": "require [Wylder] Character Skill inflicts Blood Loss"},
    }
    search_defaults = {"top": 5, "per_slot": 0}

    stacking = frozenset({
        "Physical Attack Up",
        "Improved Melee Attack Power",
        "Improved Skill Attack Power",
        "Improved Initial Standard Attack",
        "Improved Greatsword Attack Power",
        "Improved Attack Power with 3+ Greatswords Equipped",
        "Fire Attack Power Up",
        "Improved Affinity Attack Power",
    })
    dormant_ok = {"Greatswords": 0, "Katana": -2, "Curved Greatswords": -2}  # wylder.md: on-build classes for flexible builds
    curse_penalty = {
        "Taking Damage Causes Death Buildup": -15,  # Wylder doesn't block much, but it's still an instant kill
        "Taking Damage Causes Sleep Buildup": -12,
        "Taking Damage Causes Poison Buildup": -6,
        "Taking Damage Causes Rot Buildup": -6,
        "Taking Damage Causes Frost Buildup": -6,
        "Taking Damage Causes Blood Loss Buildup": -6,
        "Taking Damage Causes Madness Buildup": -6,
        "Ultimate Art Charging Impaired": DISQUALIFY,  # the Earring's fire spread is built on the Art (wylder.md)
        "Reduced Intelligence and Dexterity": -1.5,  # Dex B
        "Reduced Dexterity and Faith": -1.5,
        "Reduced Strength and Intelligence": -2.5,  # Str A
        "Reduced Faith and Strength": -2.5,
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -0.5,
        "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -3,
        "All Resistances Down": -3,
        "Lower Attack When Below Max HP": -5,
        "Poison Buildup When Below Max HP": -3,
        "Rot Buildup When Below Max HP": -3.5,
        "Reduced Vigor and Arcane": 0,  # scored through curse_maxhp; Arcane is free
        "Continuous HP Loss": -4,
    }
    curse_maxhp = RaiderCharged.curse_maxhp
    vessels = {
        "Wylder's Urn": ("RRB", "RRB"),
        "Wylder's Goblet": ("YGG", "YGG"),
        "Wylder's Chalice": ("RYW", "RBG"),
        "Soot-Covered Wylder's Urn": ("BBY", "BBY"),
        "Sealed Wylder's Urn": ("BRR", "GYY"),
        "Decrepit Wylder's Goblet": ("BGY", "BGY"),
        "Forgotten Wylder's Goblet": ("GGY", "RGW"),
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }

    def configure(self):
        # Share of this build's total damage each scope covers (CLAUDE.md "Coverage"). All guesses.
        # Shares are disjoint: "skill" is weapon-skill hits, the others are what's left.
        self.coverage = {
            "all": 1.0,  # treated as physical; elemental weapon skills depend on drops
            "skill": self.params["skill_share"],  # weapon skills. Claw Shot itself does "miniscule" damage (wiki.gg)
            "greatsword": 0.25,  # normal attacks with the starting class
            "fire": 0.05,  # Art fire spread burn; damage unpublished
            "crit": 0.03,  # crits after stance breaks
            "initial": 0.03,  # first light attack; this build leads with skills
        }

    def make_categories(self):
        pct, heal, ehp = self.pct, self.heal, self.ehp
        sustain = {fam: w for fam, w in RaiderCharged.sustain_table(self).items()
                   if "Raider" not in fam and "Totem" not in fam and fam not in DROPPED_HEALS}
        sustain.update({
            "Improved Damage Negation at Low HP": ehp([2]),  # guess: Wylder spends less time low than Raider
            "Poise": [0, 1.5, 2, 2.5],  # hand-weighted: weapon-skill wind-ups get interrupted
            "Slowly restore HP for self and nearby allies when HP is low": heal([0.2]),  # guess
            # Vigor -5 costs about 2 points; the swap is scored under utility with its Mind gain.
            "[Wylder] Improved Intelligence and Faith, Reduced Strength and Dexterity": [-5],  # guts both main stats
        })
        return {
            "damage": {
                "Physical Attack Up": pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
                "Improved Melee Attack Power": pct([5]),  # wiki.gg; assumed to cover weapon skills too (unverified)
                "Improved Skill Attack Power": pct([15], "skill"),  # wiki.gg; Claw Shot assumed not boosted (unverified)
                # 115 buildup per Claw Shot; a proc every ~60 s on a boss. Size is a guess. Only highest counts.
                BLOOD_LOSS: pct([self.params["bleed"]]),
                "Improved Greatsword Attack Power": pct([9], "greatsword"),  # wiki.gg
                "Improved Attack Power with 3+ Greatswords Equipped": pct([1.5], "greatsword"),  # guess: ~10% x 0.15 availability
                "Fire Attack Power Up": pct([4, 5, 6, 10.5, 12], "fire"),  # sizes assumed equal to physical (unverified)
                "Improved Affinity Attack Power": pct([5, 8, 10], "fire"),  # wiki.gg, per ironeye.py
                "Improved Critical Hits": pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
                "Improved Initial Standard Attack": pct([15], "initial"),  # +15% first light attack (wiki.gg)
            },
            "sustain": sustain,
            "utility": {
                # Weapon skills run on FP, so FP effects are in focus. All hand-weighted.
                "Reduced FP Consumption": [3],
                "Increased Maximum FP": [2],
                "Continuous FP Recovery": [0.5],  # 1 FP per 5 s (wiki.gg)
                "FP Restoration upon Greatsword Attacks": [1.5],  # refills between skills, greatsword share only
                "FP Restoration upon Successive Attacks": [1.5],
                "Mind": [0, 0.5, 1, 1.5],
                "[Wylder] Improved Mind, Reduced Vigor": [0.5],  # Mind +10 for Vigor -5; net of the HP cost
                "[Wylder] +1 additional Character Skill use": [4],  # the point of the Earring
                "Character Skill Cooldown Reduction": [0, 2, 3, 4],  # -5 / -7.5 / -10% (wiki.gg)
                "[Wylder] Art activation spreads fire in area": [2],  # burn feeds the Art gauge (1.03.2)
                "Ultimate Art Auto Charge": [0, 3, 4, 5],
                "Defeating enemies fills more of the Art gauge": [2, 3],
                "Critical hits fill more of the Art gauge": [1, 1.5],
                "Items confer effect to all nearby allies": [0.5],
            },
        }

    def requirements(self):
        reqs = {"base set": lambda rs: all(any(r.id == i for r in rs) for i in BASE_IDS)}
        if self.params["need_bleed"]:
            reqs["blood loss"] = lambda rs: any(r.has(BLOOD_LOSS) for r in rs)
        if self.params["no_rally"]:
            reqs["no rally"] = lambda rs: not self.has_rally(rs)
        return reqs

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        by_id = {r.id: r for r in load_relics()}
        seated = seat([by_id[i] for i in BASE_IDS], normal)
        if seated is None:
            return None
        opts.fixed_normal = seated
        opts.curse_scope = "deep"  # the cap applies to the three deep relics (the base set has none)
        opts.bucket = lambda combo: 0  # one ranking for every deep triple
        opts.buckets = 1
        if self.params["no_rally"]:
            opts.exclude = frozenset(r.id for r in relics if self.has_rally([r]))
        if self.params["need_bleed"]:
            opts.require_deep = (lambda combo: any(r.has(BLOOD_LOSS) for r in combo),)
        return opts
