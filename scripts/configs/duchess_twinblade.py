"""Duchess: Twinblade + Restage. Tables from the original scripts/duchess_twinblade.py.

Duchess starts with her dagger and switches to the first twinblade that drops.
Restage replays the last 3 s of hits at 50%, so long twinblade chains feed it.
"""
from configs.raider_charged import Config as RaiderCharged
from scoring import Build

STR_SWAP = "[Duchess] Improved Vigor and Strength, Reduced Mind"
DROPPED_HEALS = ("HP Restoration upon Greataxe Attacks", "HP Restoration upon Colossal Weapon Attacks",
                 "HP Restoration upon Great Hammer Attacks")


class Config(Build):
    nightfarer = "Duchess"
    PARAMS = {"twinblade": 0.5, "need_str": False}
    PARAM_ARGS = {
        "twinblade": {"help": "twinblade coverage"},
        "need_str": {"help": "require the Str +24 swap"},
    }

    stacking = frozenset({
        "Physical Attack Up",
        "Improved Melee Attack Power",
        "Improved Twinblade Attack Power",
        "Improved Attack Power with 3+ Twinblades Equipped",
        "[Duchess] Improved Character Skill Attack Power",
        "Improved Skill Attack Power",
        "Improved Initial Standard Attack",
        "Improved Affinity Attack Power",
    })
    prefix_weights = (
        ("Starting armament deals", 0, "damage"),  # starting dagger only
        ("Changes compatible armament's skill to", 0.3, "utility"),  # starting dagger only
    )
    # Twinblades: +3, not CLAUDE.md's neutral. The neutral rule assumes the default drop pool
    # already fits; Duchess's pool is daggers, so this raises twinblade availability.
    # Every other class (daggers included) dilutes twinblade drops.
    dormant_ok = {"Twinblades": 3}
    curse_penalty = {
        "Taking Damage Causes Death Buildup": -15,  # low HP pool; instant kill
        "Taking Damage Causes Sleep Buildup": -10,
        "Taking Damage Causes Poison Buildup": -6,
        "Taking Damage Causes Rot Buildup": -6,
        "Taking Damage Causes Frost Buildup": -6,
        "Taking Damage Causes Blood Loss Buildup": -6,
        "Taking Damage Causes Madness Buildup": -6,
        "Ultimate Art Charging Impaired": -5,  # Finale is a team tool here, not the loop
        "Reduced Intelligence and Dexterity": -3,  # Dex B is the main twinblade stat
        "Reduced Dexterity and Faith": -3,
        "Reduced Strength and Intelligence": -1.5,  # Str is half the twinblade scaling (Str D base)
        "Reduced Faith and Strength": -1.5,
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -3,  # she double-dodges constantly (duchess.md)
        "Reduced Damage Negation After Evading": -10,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -3,
        "All Resistances Down": -3,
        "Lower Attack When Below Max HP": -6,  # fragile; rarely at full HP
        "Poison Buildup When Below Max HP": -3.5,
        "Rot Buildup When Below Max HP": -4,
        "Reduced Vigor and Arcane": 0,  # scored through curse_maxhp; Arcane minor
        "Continuous HP Loss": -4,
    }
    curse_maxhp = RaiderCharged.curse_maxhp
    vessels = {
        "Duchess' Urn": ("RBB", "RBB"),
        "Duchess' Goblet": ("YYG", "YYG"),
        "Duchess' Chalice": ("BYW", "RBY"),
        "Soot-Covered Duchess' Urn": ("RRG", "RRG"),
        "Sealed Duchess' Urn": ("BBR", "GGY"),
        "Decrepit Duchess' Goblet": ("BGG", "BGG"),
        "Forgotten Duchess' Goblet": ("GYY", "RGW"),
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }

    def configure(self):
        # Share of this build's total damage each scope covers (CLAUDE.md "Coverage"). All guesses.
        self.coverage = {
            "all": 1.0,  # twinblades are physical; Restage replays whatever was dealt
            # Twinblade hits, including Restage's replay of them, discounted for runs where
            # no twinblade drops early (~0.7 availability; Duchess starts with a dagger).
            "twinblade": self.params["twinblade"],
            "restage": 0.2,  # Restage's own share, boosted by [Duchess] Improved Character Skill Attack Power
            "skill": 0.08,  # weapon skill (twinblade Spinning Slash etc.)
            "crit": 0.05,  # backstabs and stance-break crits
            "initial": 0.05,  # twinblade chains are long, so the first hit is a small share
            "affinity": 0.08,  # elemental twinblade drops and added affinity
        }

    def make_categories(self):
        pct, heal, ehp = self.pct, self.heal, self.ehp
        sustain = {fam: w for fam, w in RaiderCharged.sustain_table(self).items()
                   if "Raider" not in fam and "Totem" not in fam and fam not in DROPPED_HEALS}
        sustain.update({
            "HP Restoration upon Twinblade Attacks": heal([0.15]),  # guess: 0.3 bars x 0.5 coverage
            "HP Restoration upon Dagger Attacks": heal([0.03]),  # early game only
            "Slowly restore HP for self and nearby allies when HP is low": heal([0.2]),  # guess
            "Improved Damage Negation at Low HP": ehp([2]),  # guess
            "Poise": [0, 1, 1.5, 2],  # hand-weighted: dodge-based, but long combos get interrupted
            "Improved Poise & Damage Negation When Knocked Back by Damage": [1],  # hand-weighted
            "[Duchess] Use Character Skill for Brief Invulnerability": [6],  # hand-weighted: 0.4 s panic button on every Restage
        })
        return {
            "damage": {
                "Physical Attack Up": pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
                "Attack power increased for each Night Invader defeated": pct([20]),  # meta anchor
                "Attack power increased for each evergaol prisoner defeated": pct([5]),  # guess
                "Improved Melee Attack Power": pct([5]),  # wiki.gg (Will of the Balancers)
                "Improved Twinblade Attack Power": pct([9], "twinblade"),  # size assumed equal to greatsword's 9% (unverified)
                "Improved Attack Power with 3+ Twinblades Equipped": pct([1.5], "twinblade"),  # guess: ~10% x 0.15 availability
                "[Duchess] Improved Character Skill Attack Power": pct([20], "restage"),  # replay 50% -> 60%
                "Improved Skill Attack Power": pct([15], "skill"),  # wiki.gg; weapon skill only (unverified for Restage)
                "Improved Critical Hits": pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
                "Improved Initial Standard Attack": pct([15], "initial"),  # wiki.gg
                "Improved Affinity Attack Power": pct([5, 8, 10], "affinity"),  # wiki.gg, per ironeye.py
                "Boosts Attack Power of Added Affinity Attacks": pct([10], "affinity"),  # guess
                "Successive Attacks Boost Attack Power": pct([6]),  # guess: twinblade chains keep it up
                "[Duchess] Defeating enemies while Art is active ups attack power": pct([3]),  # +15% per Finale kill; low uptime on bosses
                "Taking attacks improves attack power": pct([2]),  # guess: she dodges rather than tanks
                "Physical attack power increases after using grease items": pct([1.5]),  # needs grease; low uptime
                # Conditional status buffs: needs a status twinblade; Restage doubles buildup. Highest tier only.
                "Attack power up when facing frostbite-afflicted enemy": pct([1.5, 2, 2.5]),
                "Attack power up when facing poison-afflicted enemy": pct([1, 1.5, 2]),
                "Attack power up when facing scarlet rot-afflicted enemy": pct([1, 1.5, 2]),
                # Str +24 on Str/Dex twinblades: guessed +12% AR on twinblade hits. Vigor +3 (~+1.3)
                # and Mind -14 (~-1.5, weapon-skill FP) roughly cancel and aren't scored separately.
                STR_SWAP: pct([12], "twinblade"),
                "Strength": [0, 1, 1.5, 2],  # guess; half the twinblade scaling
                "Dexterity": [0, 1.5, 2, 3],  # guess; Dex B, the main twinblade stat
                "Arcane": [0, 0.3, 0.5, 0.8],  # only on bleed twinblades
                "Improved Stance-Breaking when Two-Handing": [1.5],  # hand-weighted: twinblades are two-handed
                "Improved Stance-Breaking when Wielding Two Armaments": [0.5],  # hand-weighted: rarely power-stancing
                "Starting armament inflicts blood loss": [0.5],  # starting dagger only, early game
                "Starting armament inflicts frost": [0.5],
                "Starting armament inflicts poison": [0.3],
            },
            "sustain": sustain,
            "utility": {
                # All hand-weighted.
                "Character Skill Cooldown Reduction": [0, 3, 4, 5],  # Restage is her main multiplier (12 s cooldown)
                "Ultimate Art Auto Charge": [0, 2.5, 3.5, 4.5],  # Finale: team invisibility and aggro reset
                "Defeating enemies fills more of the Art gauge": [2, 3],
                "Critical hits fill more of the Art gauge": [1, 1.5],
                "Reduced FP Consumption": [1.5],  # weapon skills only
                "Increased Maximum FP": [1],
                "FP Restoration upon Twinblade Attacks": [1.5],
                "FP Restoration upon Successive Attacks": [1],
                "Mind": [0, 0.3, 0.5, 0.8],
                "[Duchess] Improved Mind and Faith, Reduced Intelligence": [0.3],  # Mind +3; Int and Faith unused
                "[Duchess] Become difficult to spot and silence footsteps after landing critical from behind": [0.5],
                "Items confer effect to all nearby allies": [0.5],
            },
        }

    def requirements(self):
        reqs = {"rally": self.has_rally}  # non-negotiable for melee
        if self.params["need_str"]:
            reqs["str_swap"] = lambda rs: any(r.has(STR_SWAP) for r in rs)
        return reqs

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        opts.require_all = tuple(self.requirements().values())
        return opts

    def summary_flags(self, relics):
        return "STR SWAP" if any(r.has(STR_SWAP) for r in relics) else ""
