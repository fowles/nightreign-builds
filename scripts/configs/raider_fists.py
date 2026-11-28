"""Raider: Fists. raider_charged's tables with fist overrides, from the original scripts/raider_fists.py.

A Fists Dormant Power brings fists into the drop pool; Raider swaps from the
starting Greataxe to paired fists once one drops. Every loadout must carry a
Fists Dormant Power.
"""
from configs.raider_charged import Config as RaiderCharged

FISTS = "Fists"
OFF_PLAN = {
    "Improved Colossal Weapon Attack Power",
    "Improved Great Hammer Attack Power",
    "Improved Colossal Sword Attack Power",
    "Improved Attack Power with 3+ Colossal Weapons Equipped",
    "Improved Attack Power with 3+ Great Hammers Equipped",
}


def has_fists(relics):
    return any(FISTS in r.dormant for r in relics)


class Config(RaiderCharged):
    search_defaults = {"per_slot": 60}

    # Share of this build's total damage each scope covers (CLAUDE.md "Coverage"). All guesses.
    coverage = {
        "all": 1.0,  # all physical: fist strikes, Retaliate, Totem Stela
        "fist": 0.6,  # main weapon once the Dormant Power delivers one
        "greataxe": 0.15,  # starting weapon, carried until a fist drops
        "skill": 0.15,  # charged Retaliate punch; a skill, so fist buffs don't apply (unverified)
        "crit": 0.05,  # fast strikes into stance breaks
        "initial": 0.04,  # first strike of long fist chains is a small share
    }
    stacking = (RaiderCharged.stacking | {"Improved Fist Attack Power", "Improved Attack Power with 3+ Fists Equipped"}) - OFF_PLAN
    prefix_weights = (
        ("Starting armament deals", -0.3, "damage"),  # converts the Greataxe, which is short-lived here
        ("Starting armament inflicts blood loss", 0.3, "damage"),
    )
    dormant_ok = {FISTS: 0}  # every other class is dormant_bad: it dilutes the fist pool

    def damage_table(self):
        # The Raider table uses scopes this coverage lacks (colossal etc.; zeroed below),
        # so build it under the Raider coverage, as the original script did.
        own = self.coverage
        self.coverage = RaiderCharged.coverage
        table = RaiderCharged.damage_table(self)
        self.coverage = own
        pct = self.pct
        table.update({
            "Improved Fist Attack Power": pct([10], "fist"),  # size guessed, like other weapon classes
            "Improved Attack Power with 3+ Fists Equipped": pct([3], "fist"),  # guess: ~10% x 0.3 availability with the Dormant Power
            "Improved Greataxe Attack Power": pct([10], "greataxe"),
            "Improved Attack Power with 3+ Greataxes Equipped": pct([1.5], "greataxe"),
            "Improved Colossal Weapon Attack Power": [0],  # off-plan
            "Improved Great Hammer Attack Power": [0],
            "Improved Colossal Sword Attack Power": [0],
            "Improved Attack Power with 3+ Colossal Weapons Equipped": [0],
            "Improved Attack Power with 3+ Great Hammers Equipped": [0],
            "Improved Critical Hits": pct([18, 23], "crit"),
            "Improved Initial Standard Attack": pct([15], "initial"),
            "Improved Stance-Breaking when Two-Handing": [2],  # hand-weighted: two-handing fists equips the pair
            "Improved Stance-Breaking when Wielding Two Armaments": [2],  # hand-weighted: unknown which one paired fists trigger
        })
        return table

    def sustain_table(self):
        table = RaiderCharged.sustain_table(self)
        table.update({
            "HP Restoration upon Fist Attacks": self.heal([0.3]),  # guess: ~0.5 bars from many fast hits x 0.6 coverage
            "HP Restoration upon Greataxe Attacks": self.heal([0.045]),  # 0.3 x 0.15
            "HP Restoration upon Colossal Weapon Attacks": [0],
            "HP Restoration upon Great Hammer Attacks": [0],
            "Poise": [0, 2, 2.5, 3],  # hand-weighted: trading strikes up close
        })
        return table

    def utility_table(self):
        table = RaiderCharged.utility_table(self)
        table["FP Restoration upon Fist Attacks"] = [0.5]  # Raider spends little FP; weapon skills only
        return table

    def dormant_penalty(self, dormant):
        """Extra Fists copies don't count as dilution (nor do repeats of any one class)."""
        return super().dormant_penalty(dormant) - self.dormant_extra * (len(dormant) - len(set(dormant)))

    def requirements(self):
        return {"fists dormant": has_fists}

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        # Fists Dormant Power relics are always candidates, however low their solo score.
        opts.always = lambda r: FISTS in r.dormant
        opts.bucket = lambda combo: (self.has_rally(combo), has_fists(combo))
        opts.buckets = 4
        opts.require_all = (has_fists,)
        return opts
