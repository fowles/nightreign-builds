"""Raider: charged heavy attacks + sustain. Tables from the original scripts/raider_charged.py.

Two-handed heavy weapon (starting Greataxe, or a Colossal Weapon / Great Hammer
that drops), fishing for charged heavy attacks between Retaliate counters.
Raider tanks hits on purpose, so rally, max HP and negation carry the sustain.
"""
from scoring import DISQUALIFY, Build


class Config(Build):
    nightfarer = "Raider"

    # Share of this build's total damage each scope covers (CLAUDE.md "Coverage").
    # Weapon shares are how often each class ends up as the main weapon across runs.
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

    # Prefix rules for effects not listed in the tables.
    prefix_weights = [
        ("Starting armament deals", -1, "damage"),  # converts the physical starting Greataxe
        ("Starting armament inflicts blood loss", 1, "damage"),  # guess: bleed on slow heavy hits, starting weapon only
    ]

    dormant_ok = {"Greataxes": 0, "Colossal Weapons": 0, "Great Hammers": 0, "Colossal Swords": -1}

    curse_penalty = {
        "Taking Damage Causes Death Buildup": DISQUALIFY,  # Raider takes hits on purpose
        "Taking Damage Causes Sleep Buildup": DISQUALIFY,
        "Taking Damage Causes Poison Buildup": -8,
        "Taking Damage Causes Rot Buildup": -8,
        "Taking Damage Causes Frost Buildup": -8,
        "Taking Damage Causes Blood Loss Buildup": -8,
        "Taking Damage Causes Madness Buildup": -8,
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
        "Poison Buildup When Below Max HP": -4.5,
        "Rot Buildup When Below Max HP": -5,
        "Reduced Vigor and Arcane": 0,  # scored through CURSE_MAXHP; Arcane is free
        "Continuous HP Loss": -4,
    }

    # Curses that lower max HP, as a percentage, applied inside the eHP product.
    curse_maxhp = {
        "Reduced Vigor and Arcane": -5,  # guess: mirrors the Vigor +3 relic (+5% max HP)
    }

    # name -> (normal colors, deep colors); "W" = any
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
        # category -> family -> tier weights. Stamina effects (incl. Endurance and the
        # stamina half of the [Raider] buff) are deliberately unweighted.
        return {
            "damage": {
                "Physical Attack Up": self.pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
                "Attack power increased for each Night Invader defeated": self.pct([20]),  # meta-top
                "Attack power increased for each evergaol prisoner defeated": self.pct([5]),  # guess: size and evergaol count unknown
                "[Raider] Damage taken while using Character Skill improves attack power and stamina": self.pct([5]),  # +10% x ~0.5 uptime (20 s)
                "Taking attacks improves attack power": self.pct([5]),  # guess: ~10% x 0.5 uptime; Raider takes hits on purpose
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
            },
            "sustain": {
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
