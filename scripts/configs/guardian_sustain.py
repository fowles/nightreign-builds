"""Guardian: sustain + guard counters + Ultimate Art regen. Tables from the original scripts/guardian_sustain.py."""
from scoring import DISQUALIFY, Build


class Config(Build):
    nightfarer = "Guardian"

    # Share of this build's total damage each scope covers (CLAUDE.md "Coverage").
    coverage = {
        "all": 1.0,  # halberd hits, skills, counters: effectively all physical
        "guard_counter": 0.35,  # guess: guard counters are a big but minor share of damage
        "skill": 0.05,  # guess: Whirlwind is used for its negation buff, not its damage
        "crit": 0.03,  # guess: ripostes/backstabs are rare for a guard tank
    }

    # Attack buffs: every copy counts, across tiers and duplicates.
    stacking = frozenset({
        "Improved Guard Counters",
        "Physical Attack Up",
        "Improved Halberd Attack Power",
        "Improved Attack Power with 3+ Halberds Equipped",
        "Improved Melee Attack Power",
        "Improved Skill Attack Power",
    })

    # Prefix rules for effects not listed in the tables.
    prefix_weights = [
        ("Starting armament deals", -1, "damage"),  # converts physical halberd damage
    ]

    dormant_ok = {"Halberds": 0, "Greatshields": -1}

    curse_penalty = {
        "Ultimate Art Charging Impaired": DISQUALIFY,
        "Taking Damage Causes Death Buildup": DISQUALIFY,
        "Taking Damage Causes Sleep Buildup": DISQUALIFY,
        "Taking Damage Causes Poison Buildup": -8,
        "Taking Damage Causes Rot Buildup": -8,
        "Taking Damage Causes Frost Buildup": -8,
        "Taking Damage Causes Blood Loss Buildup": -8,
        "Taking Damage Causes Madness Buildup": -8,
        "Reduced Intelligence and Dexterity": -0.5,
        "Reduced Dexterity and Faith": -0.5,
        "Reduced Strength and Intelligence": -1.5,
        "Reduced Faith and Strength": -1.5,
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -0.5,
        "Reduced Damage Negation After Evading": -8,  # very bad: missed dodges hurt (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -3,
        "All Resistances Down": -3,
        "Lower Attack When Below Max HP": -3,
        "Poison Buildup When Below Max HP": -3.5,
        "Rot Buildup When Below Max HP": -4,
        "Reduced Vigor and Arcane": 0,  # scored through CURSE_MAXHP; Arcane is free
        "Continuous HP Loss": -4,
    }

    # Curses that lower max HP, as a percentage, applied inside the eHP product.
    curse_maxhp = {
        "Reduced Vigor and Arcane": -5,  # guess: mirrors the Vigor +3 relic (+5% max HP)
    }

    # name -> (normal colors, deep colors); "W" = any
    vessels = {
        "Guardian's Urn": ("RYY", "RYY"),
        "Guardian's Goblet": ("BBG", "BBG"),
        "Guardian's Chalice": ("BYW", "RBY"),
        "Soot-Covered Guardian's Urn": ("RGG", "RGG"),
        "Sealed Guardian's Urn": ("YYR", "GGB"),
        "Decrepit Guardian's Goblet": ("YGG", "YGG"),
        "Forgotten Guardian's Goblet": ("GBB", "RBW"),
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }

    def make_categories(self):
        return {"damage": self.damage_table(), "sustain": self.sustain_table(), "utility": self.utility_table()}

    def damage_table(self):
        return {
    "Improved Guard Counters": self.pct([23, 25, 29], "guard_counter"),  # wiki.gg, post-1.03; tier labels unverified
    "Guard counter is given a boost based on current HP": self.pct([18], "guard_counter"),  # guess; wiki.gg: +0.045-0.065 dmg per 1 HP
    "[Guardian] Successful guards send out shockwaves while ability is active": [7],
    "Physical Attack Up": self.pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
    "Attack power increased for each Night Invader defeated": self.pct([20]),  # meta-top
    "Attack power increased for each evergaol prisoner defeated": self.pct([5]),  # guess: size and evergaol count unknown
    "Improved Halberd Attack Power": self.pct([10]),  # size guessed
    "Improved Melee Attack Power": self.pct([5]),  # wiki.gg (Will of the Balancers)
    "Improved Skill Attack Power": self.pct([15], "skill"),  # wiki.gg (Will of the Balancers)
    "Improved Critical Hits": self.pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
    "Taking attacks improves attack power": self.pct([3]),  # guess: ~10% x 0.3 uptime; unknown if blocks count
    "Strength": [0, 1, 1.5, 2],
    "Improved Attack Power with 3+ Halberds Equipped": [0.5],
    "[Guardian] Creates whirlwind when charging halberd attacks": [1],
        }

    def sustain_table(self):
        return {
    # Self
    # Rally: meta anchor, non-negotiable for melee. Base heals 1.5 bars per fight
    # (50% eHP on its own); +1/+2 heal 25%/35% more.
    "Partial HP Restoration upon Post-Damage Attacks": self.heal([1.5, 1.875, 2.025]),
    "HP Recovery From Successful Guarding": self.heal([0.9]),  # guess: ~60 blocks x 1.5%
    "HP Restoration upon Thrusting Counterattack": self.heal([0.25, 0.33]),  # 10 x 2.5% guess / 3.3%
    "HP Restoration upon Halberd Attacks": self.heal([0.3]),  # guess
    "Continuous HP Recovery": self.heal([0.25]),  # guess
    "Slowly restore HP for self and nearby allies when HP is low": self.heal([0.25]),  # guess
    "Increased Maximum HP": self.ehp([10]),  # guess: size unsourced
    "Max HP increased for each great enemy defeated at a Great Church.": self.ehp([2.5]),  # guess: ~5% x 0.5 availability
    "Vigor": self.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
    "Improved Flask HP Restoration": self.heal([0.1]),  # +10% of ~1 bar of flask healing
    "Max HP Up with 3+ Greatshields Equipped": self.ehp([1]),  # guess, rarely active
    "HP restored when using medicinal boluses, etc.": self.heal([0.03, 0.05]),  # guess
    # Team
    "[Guardian] Slowly restores nearby allies' HP while Art is active": self.team([16.7]),  # guess
    "[Guardian] Character Skill Boosts Damage Negation of Nearby Allies": self.team([13.6]),  # 12%
    "Flask Also Heals Allies": self.team([10]),  # guess
    "Defeating enemies restores HP for allies but not for self": self.team([2.5]),  # guess
    "Draw enemy attention while guarding": [3],  # hand-weighted: aggro, not eHP
    # Defense
    "Improved Physical Damage Negation": self.negation([8, 10.5, 12], "physical"),  # base guessed
    "Improved Affinity Damage Negation": self.negation([6, 10.5, 12], "affinity"),
    "Improved Damage Negation at Low HP": self.ehp([2.5]),  # guess: eHP factor, low uptime
    "Improved Poise & Damage Negation When Knocked Back by Damage": [1.5],  # hand-weighted
    "Poise": [0, 1.5, 2, 2.5],  # hand-weighted: stagger, not eHP
    "Fire Damage Negation Up": self.negation([10], "fire"),  # guessed
    "Improved Fire Damage Negation": self.negation([10, 15, 16], "fire"),
    "Holy Damage Negation Up": self.negation([10], "holy"),
    "Improved Holy Damage Negation": self.negation([10, 15, 16], "holy"),
    "Lightning Damage Negation Up": self.negation([10], "lightning"),
    "Improved Lightning Damage Negation": self.negation([10, 15, 16], "lightning"),
    "Magic Damage Negation Up": self.negation([10], "magic"),
    "Improved Magic Damage Negation": self.negation([10, 15, 16], "magic"),
    # Stat swaps that cost Vigor
    "[Guardian] Improved Strength and Dexterity, Reduced Vigor": [-2],
    "[Guardian] Improved Mind and Faith, Reduced Vigor": [-4],
        }

    def utility_table(self):
        return {
    # Ultimate Art regen
    "Successful guarding fills more of the Art gauge": [9, 11],
    "Ultimate Art Auto Charge": [0, 5, 7, 9],
    "Critical hits fill more of the Art gauge": [2, 3],
    "Defeating enemies fills more of the Art gauge": [3, 4],
    "Character Skill Cooldown Reduction": [0, 1, 1.5, 2],
    "[Guardian] Increased duration for Character Skill": [1],
        }
