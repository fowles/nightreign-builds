"""Undertaker: successive-attack light chains, survivability first.

Tables from the original scripts/undertaker_successive.py. Undertaker keeps light-attack
chains going inside Trance (30% negation, hyperarmor), so the chain-finisher buff and
Glass Necklace's `Successive Attacks Boost Attack Power` stay up. Rally pays back every
hit Trance tanks. Glass Necklace (R01931, Green) is locked into a normal slot unless
--no-necklace. Weapon-drop variants (twinblade, curved, fist) must carry a Dormant Power
for their weapon.

Weapon variants (--weapon):
  hammer     one hammer, two-handed or with a seal (Undertaker's Hammer, Marika's Hammer)
  dual       power-stanced hammers (two light-chain hammers)
  twinblade  a Str/Dex twinblade drop, with the [Undertaker] Dex swap
  curved     a curved sword drop; every loadout must carry the [Undertaker] Dex swap
  fist       paired fists from a drop (Caestus, Spiked Caestus, Katar...), no Dex swap
"""
from scoring import DISQUALIFY, Build, load_relics

NECKLACE = "R01931"  # Glass Necklace
DEX_SWAP = "[Undertaker] Improved Dexterity, Reduced Vigor and Faith"
MIND_SWAP = "[Undertaker] Improved Mind and Faith, Reduced Strength"
CHAIN = "[Undertaker] Attack power increased by landing the final blow of a chain attack"
ART_BUFF = "[Undertaker] Activating Ultimate Art increases attack power"
HEX_TRANCE = "[Undertaker] Executing Art readies Character Skill"
# Dex swap costs Vigor -5 (~-4% max HP = -1.6) and Faith -13 (~-4% damage on a
# Faith A kit = -1.6; more on Marika's Hammer). Guesses.
STAT_COST = -3.2

# Per weapon: the weapon-class scope's coverage, plus class-specific families.
# Coverage = share of total damage dealt with that class across runs (guesses).
WEAPONS = {
    "hammer": dict(scope=0.7, cls="Hammer", plural="Hammers", three=0.15, two_hand=2, two_arm=1, dex_swap=None),
    "dual": dict(scope=0.7, cls="Hammer", plural="Hammers", three=0.3, two_hand=0.5, two_arm=3, dex_swap=None),
    # Blade classes need a drop and a Dex swap; the starting hammer covers the early run.
    "twinblade": dict(scope=0.5, cls="Twinblade", plural="Twinblades", three=0.1, two_hand=2, two_arm=0.5, dex_swap=12),
    # Curved swords lean on Dex (Scimitar, Shamshir, Bandit's Curved Sword), so Dex
    # 13 -> 32 gains more than on a Str/Dex twinblade: guessed +20% AR (unverified).
    # The swap is required: without it the class isn't worth picking up.
    "curved": dict(scope=0.5, cls="Curved Sword", plural="Curved Swords", three=0.2, two_hand=0.5, two_arm=2, dex_swap=20, require_dex=True),
    # Fists come paired and chain fast. Str/Dex scaling, so no stat swap needed.
    "fist": dict(scope=0.5, cls="Fist", plural="Fists", three=0.25, two_hand=0.5, two_arm=3, dex_swap=None, drop=True),
}


class Config(Build):
    nightfarer = "Undertaker"
    PARAMS = {"weapon": "hammer", "no_necklace": False}
    PARAM_ARGS = {
        "weapon": {"choices": list(WEAPONS)},
        "no_necklace": {"help": "don't lock Glass Necklace in"},
    }
    search_defaults = {"per_slot": 60, "keep": 1500}
    curse_maxhp = {"Reduced Vigor and Arcane": -5}  # guess: mirrors Vigor +3
    vessels = {
        "Undertaker's Urn": ("BGG", "BGG"),
        "Undertaker's Goblet": ("RYY", "RYY"),
        "Undertaker's Chalice": ("GYW", "BGY"),
        "Soot-Covered Undertaker's Urn": ("RRB", "RRB"),
        "Sealed Undertaker's Urn": ("GBB", "YRR"),  # normal colors unverified (wiki.gg)
        "Sealed Undertaker's Urn (Fextralife colors)": ("GGB", "YRR"),
        "Decrepit Undertaker's Goblet": ("RBB", "RBB"),  # normal colors unverified
        "Forgotten Undertaker's Goblet": ("YYR", "BYW"),  # unverified
        "Sacred Erdtree Grail": ("YYY", "YYY"),
        "Spirit Shelter Grail": ("GGG", "GGG"),
        "Giant's Cradle Grail": ("BBB", "BBB"),
        "Scadutree Grail": ("RRR", "RRR"),
    }

    def configure(self):
        w = self.w = WEAPONS[self.params["weapon"]]
        blade = self.blade = w["dex_swap"] is not None
        drop = self.drop = w.get("drop", blade)  # main weapon needs a drop; the starting hammer covers the early run
        cls, plural = w["cls"], w["plural"]
        self.coverage = {
            "all": 1.0,  # everything is physical: hammer chains, Hex
            "weapon": w["scope"],
            # Starting hammer before a blade drops (blade variants only).
            "hammer": 0.2 if drop else 0.0,
            "initial": 0.12,  # first hit of each light chain: ~1/5 of chain damage x ~0.6 of damage from light chains
            "skill": 0.05,  # weapon skill (Prayerful Strike heals; small damage share)
            "crit": 0.04,  # stance-break crits; Trance chains break stance well
        }
        self.stacking = frozenset({
            "Physical Attack Up",
            "Improved Melee Attack Power",
            f"Improved {cls} Attack Power",
            f"Improved Attack Power with 3+ {plural} Equipped",
            "Improved Hammer Attack Power",
            "Improved Skill Attack Power",
            "Improved Initial Standard Attack",
        })
        # Starting armament conversions turn the physical starting hammer elemental.
        self.prefix_weights = (
            ("Starting armament deals", -0.3 if drop else -1, "damage"),
            ("Starting armament inflicts", 0.2 if drop else 0.5, "damage"),
            ("Changes compatible armament's incantation", 0, "utility"),
        )
        # Drop variants must carry their own weapon's Dormant Power, so it scores
        # neutral; a Hammers one would dilute it.
        self.dormant_ok = {plural: 0, "Hammers": -1} if drop else {"Hammers": 0}
        self.curse_penalty = {
            "Taking Damage Causes Death Buildup": DISQUALIFY,  # frontline tank in Trance
            "Taking Damage Causes Sleep Buildup": DISQUALIFY,
            "Taking Damage Causes Poison Buildup": -6,
            "Taking Damage Causes Rot Buildup": -6,
            "Taking Damage Causes Frost Buildup": -6,
            "Taking Damage Causes Blood Loss Buildup": -6,
            "Taking Damage Causes Madness Buildup": -6,
            "Ultimate Art Charging Impaired": -10,  # Art buff and Hex -> Trance both ride on Hex
            "Reduced Intelligence and Dexterity": -3 if blade else -1 if drop else -0.5,
            "Reduced Dexterity and Faith": -4 if blade else -2.5,
            "Reduced Strength and Intelligence": -2.5 if blade else -5,  # Str A
            "Reduced Faith and Strength": -3 if blade else -5,
            "Reduced Rune Acquisition": -1,
            "Repeated Evasions Lower Damage Negation": -0.5,  # Trance dashes, she mostly tanks
            "Reduced Damage Negation After Evading": -10,  # very bad (CLAUDE.md)
            "Reduced Damage Negation for Flask Usages": -2.5,
            "Reduced Flask HP Restoration": -3,
            "Near Death Reduces Max HP": -3,
            "All Resistances Down": -3,
            "Lower Attack When Below Max HP": -5,
            "Poison Buildup When Below Max HP": -4,
            "Rot Buildup When Below Max HP": -4,
            "Reduced Vigor and Arcane": 0,  # scored through curse_maxhp; Arcane is free
            "Continuous HP Loss": -4,
        }

    def make_categories(self):
        pct, heal, ehp, negation, team = self.pct, self.heal, self.ehp, self.negation, self.team
        w, blade, drop = self.w, self.blade, self.drop
        cls, plural = w["cls"], w["plural"]
        damage = {
            "Physical Attack Up": pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
            "Attack power increased for each Night Invader defeated": pct([20]),  # meta anchor
            "Attack power increased for each evergaol prisoner defeated": pct([5]),  # guess
            "Improved Melee Attack Power": pct([5]),  # wiki.gg (Will of the Balancers)
            # +12% for 20 s after a chain finisher (wiki.gg, post-1.03.2 buff). The
            # build lives in light chains, so uptime ~0.8. Copies assumed not to stack (unverified).
            CHAIN: pct([9.6]),
            # +14% for 40 s after Hex (wiki.gg). Hex roughly every 80 s with Auto Charge
            # and Confluence: uptime ~0.5. Copies assumed not to stack (unverified).
            ART_BUFF: pct([7]),
            # Glass Necklace: +5% ramping to +6.5% then +9% (wiki.gg, possibly pre-1.03.2
            # nerf). Average ~6% while chaining (unverified).
            "Successive Attacks Boost Attack Power": pct([6]),
            f"Improved {cls} Attack Power": pct([10], "weapon"),  # size guessed
            f"Improved Attack Power with 3+ {plural} Equipped": pct([10 * w["three"]], "weapon"),  # ~10% x availability
            "Improved Skill Attack Power": pct([15], "skill"),  # wiki.gg; weapon skill only
            "Improved Critical Hits": pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
            "Improved Initial Standard Attack": pct([15], "initial"),  # wiki.gg
            "Taking attacks improves attack power": pct([4]),  # guess: Trance tanks hits on purpose
            "Physical attack power increases after using grease items": pct([1.5]),  # needs grease; low uptime
            # Conditional status buffs need a status weapon or teammate; highest tier only.
            "Attack power up when facing frostbite-afflicted enemy": pct([1, 1.5, 2]),
            "Attack power up when facing poison-afflicted enemy": pct([1, 1.5, 2]),
            "Attack power up when facing scarlet rot-afflicted enemy": pct([1, 1.5, 2]),
            "Strength": [0, 1.5, 2, 3],  # guess; Str A
            "Faith": [0, 1, 1.5, 2],  # guess; Faith A, Marika's Hammer
            "Dexterity": [0, 1, 1.5, 2] if blade else [0, 0.5, 0.8, 1] if drop else [0, 0, 0, 0],
            "Improved Stance-Breaking when Two-Handing": [w["two_hand"]],  # hand-weighted
            "Improved Stance-Breaking when Wielding Two Armaments": [w["two_arm"]],  # hand-weighted
            MIND_SWAP: [-8],  # Str -15 on a Str A build
            "[Revenant] Improved Strength, Reduced Faith": [0],  # tagged for Revenant: wasted
        }
        if blade:
            # Dex +19 on a Str/Dex blade: guessed +12% AR on blade hits. Its Vigor and
            # Faith costs are scored in penalties (see stat_cost()).
            damage[DEX_SWAP] = pct([w["dex_swap"]], "weapon")
        if drop:
            damage["Improved Hammer Attack Power"] = pct([10], "hammer")
        sustain = {
            # Rally: meta anchor, non-negotiable for melee. Trance eats a hit, the next
            # chain heals it back.
            "Partial HP Restoration upon Post-Damage Attacks": heal([1.5, 1.875, 2.025]),
            f"HP Restoration upon {cls} Attacks": heal([0.25 * w["scope"] / 0.7]),  # guess: light chains proc often
            "Continuous HP Recovery": heal([0.25]),  # guess
            "Slowly restore HP for self and nearby allies when HP is low": heal([0.25]),  # guess
            "Improved Flask HP Restoration": heal([0.1]),
            "HP restored when using medicinal boluses, etc.": heal([0.03, 0.05]),
            "Increased Maximum HP": ehp([10]),  # guess: size unsourced
            "Max HP increased for each great enemy defeated at a Great Church.": ehp([2.5]),
            "Vigor": ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
            "Improved Physical Damage Negation": negation([8, 10.5, 12], "physical"),  # base guessed
            "Improved Affinity Damage Negation": negation([6, 10.5, 12], "affinity"),
            "Improved Damage Negation at Low HP": ehp([3]),  # guess
            "Fire Damage Negation Up": negation([10], "fire"),
            "Improved Fire Damage Negation": negation([10, 15, 16], "fire"),
            "Holy Damage Negation Up": negation([10], "holy"),
            "Improved Holy Damage Negation": negation([10, 15, 16], "holy"),
            "Lightning Damage Negation Up": negation([10], "lightning"),
            "Improved Lightning Damage Negation": negation([10, 15, 16], "lightning"),
            "Magic Damage Negation Up": negation([10], "magic"),
            "Improved Magic Damage Negation": negation([10, 15, 16], "magic"),
            # One extra Trance (8 s of 30% negation + hyperarmor) per Hex, ~every 80 s:
            # ~+0.1 Trance uptime x 30% = ~3% negation of everything. Its +10% damage
            # piece (~1%) is folded in here, not scored as damage.
            HEX_TRANCE: negation([4], "all"),
            "Poise": [0, 1, 1.5, 2],  # hand-weighted: Trance already gives hyperarmor
            "Improved Poise & Damage Negation When Knocked Back by Damage": [1.5],  # hand-weighted
            # Team
            "Flask Also Heals Allies": team([10]),  # guess
            "Defeating enemies restores HP for allies but not for self": team([2.5]),  # guess
            # Hex heals allies it passes through (30% max HP + 100); hitting them on the
            # way to a boss is occasional (guess).
            "[Undertaker] Contact with allies restores their HP while Ultimate Art is activated": team([3]),
        }
        if drop:
            sustain["HP Restoration upon Hammer Attacks"] = heal([0.07])  # early run only
        utility = {
            # All hand-weighted. Trance uptime is this build's defense, so cooldown is worth more than usual.
            "Character Skill Cooldown Reduction": [0, 3, 4.5, 6],
            "Ultimate Art Auto Charge": [0, 2, 3, 4],  # Hex drives the Art buff and Hex -> Trance
            "Defeating enemies fills more of the Art gauge": [2, 3],
            "Critical hits fill more of the Art gauge": [1, 1.5],
            "FP Restoration upon Successive Attacks": [1],
            f"FP Restoration upon {cls} Attacks": [1],  # weapon skill FP (Prayerful Strike)
            "Reduced FP Consumption": [0.5],
            "Increased Maximum FP": [0.3],
            "Items confer effect to all nearby allies": [0.5],
        }
        return {"damage": damage, "sustain": sustain, "utility": utility}

    def hook_effects(self, ctx):
        if DEX_SWAP in ctx.tiers:
            ctx.parts["penalties"] += STAT_COST

    def requirements(self):
        reqs = {"rally": self.has_rally}  # non-negotiable for melee
        if not self.params["no_necklace"]:
            reqs["Glass Necklace"] = lambda rs: any(r.id == NECKLACE for r in rs)  # locked in by search
        if self.drop:
            plural = self.w["plural"]
            reqs[f"{plural} Dormant Power"] = lambda rs: any(plural in r.dormant for r in rs)
        if self.w.get("require_dex"):
            reqs["Dex swap"] = lambda rs: any(r.has(DEX_SWAP) for r in rs)
        return reqs

    def vessel_ok(self, normal, deep):
        # Glass Necklace is Green: it needs a Green or White normal slot.
        return self.params["no_necklace"] or any(c in "GW" for c in normal)

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        reqs = self.requirements()
        variant = [ok for name, ok in reqs.items() if name not in ("rally", "Glass Necklace")]
        opts.prefer = tuple(variant)  # qualifying relics and triples rank first
        opts.require_all = tuple(reqs.values())
        if not self.params["no_necklace"]:
            opts.lock = tuple(r for r in load_relics() if r.id == NECKLACE)
        return opts

    def summary_flags(self, relics):
        return ""
