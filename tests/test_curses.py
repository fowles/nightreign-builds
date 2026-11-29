"""Shared curse rules (scripts/scoring/curses.py) and how configs override them.

Run: uv run -m unittest tests.test_curses -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import scoring  # noqa: E402
from scoring import DISQUALIFY  # noqa: E402
from scoring.engine import Ctx  # noqa: E402

MELEE = ("guardian_sustain", "duchess_twinblade", "raider_charged", "raider_fists", "undertaker_successive", "wylder_skill")
RANGED = (("ironeye", {"build": "isa"}), ("ironeye", {"build": "poison"}), ("revenant_incant", {"build": "general"}))
EVADE = "Reduced Damage Negation After Evading"


def pen(build, curse, n=1, tiers=()):
    ctx = Ctx([], None)
    ctx.tiers = dict.fromkeys(tiers, 0)
    ctx.curses = {curse: n}
    return build.curse_penalty_for(curse, n, ctx)


def builds(names):
    return [scoring.get(n) for n in names]


def ranged():
    return [scoring.get(n, **p) for n, p in RANGED]


class CurseRulesTest(unittest.TestCase):
    def test_lethal_on_hit_disqualifies_melee_and_is_minor_for_ranged(self):
        for a in ("Death", "Sleep", "Madness"):
            c = f"Taking Damage Causes {a} Buildup"
            for b in builds(MELEE):
                self.assertEqual(pen(b, c), DISQUALIFY, (b.name, c))
            for b in ranged():
                self.assertGreater(pen(b, c), -3, (b.name, c))

    def test_melee_builds_agree_and_ranged_is_lighter(self):
        curses = [f"Taking Damage Causes {a} Buildup" for a in ("Poison", "Rot", "Blood Loss", "Frost")]
        curses += ["Poison Buildup When Below Max HP", "Rot Buildup When Below Max HP", "Lower Attack When Below Max HP"]
        for c in curses:
            melee = {pen(b, c) for b in builds(MELEE)}
            self.assertEqual(len(melee), 1, c)
            for b in ranged():
                self.assertGreater(pen(b, c), min(melee), (b.name, c))

    def test_burst_on_hit_is_worse_than_dot_for_melee(self):
        for b in builds(MELEE):
            for burst in ("Blood Loss", "Frost"):
                for dot in ("Poison", "Rot"):
                    self.assertLess(pen(b, f"Taking Damage Causes {burst} Buildup"), pen(b, f"Taking Damage Causes {dot} Buildup"), b.name)

    def test_art_charging_is_flat_for_everyone(self):
        for b in builds(MELEE) + ranged() + builds(["executor_sleep", "raider_dregs"]):
            self.assertEqual(pen(b, "Ultimate Art Charging Impaired"), -3, b.name)

    def test_evading_curse_disqualifies_all_but_guardian(self):
        for b in builds(MELEE) + ranged():
            want = -5 if b.nightfarer == "Guardian" else DISQUALIFY
            self.assertEqual(pen(b, EVADE), want, b.name)

    def test_all_resistances_down_compounds(self):
        b = scoring.get("guardian_sustain")
        one, two, three = (pen(b, "All Resistances Down", n) for n in (1, 2, 3))
        self.assertEqual(one, -3)
        self.assertLess(two, 2 * one)
        self.assertLess(three - two, two - one)

    def test_rune_curse_accelerates(self):
        b = scoring.get("wylder_skill")
        self.assertEqual(pen(b, "Reduced Rune Acquisition"), -1)
        self.assertLessEqual(pen(b, "Reduced Rune Acquisition", 2), -5)

    def test_hp_loss_needs_regen(self):
        b = scoring.get("raider_charged")
        raw = pen(b, "Continuous HP Loss")
        offset = pen(b, "Continuous HP Loss", tiers=["Continuous HP Recovery"])
        self.assertLessEqual(raw, -10)
        self.assertGreater(offset, -3)

    def test_dregs_rot_heal_offsets_hp_loss(self):
        b = scoring.get("raider_dregs")
        self.assertGreater(pen(b, "Continuous HP Loss", tiers=["Rot in Vicinity Causes Continuous HP Recovery"]), -3)

    def test_engine_overrides_survive(self):
        ex = scoring.get("executor_sleep")
        self.assertEqual(pen(ex, "Taking Damage Causes Sleep Buildup", 2), 0)
        dregs = scoring.get("raider_dregs")
        self.assertGreater(pen(dregs, "Taking Damage Causes Rot Buildup"), -1)
        self.assertEqual(pen(dregs, "Taking Damage Causes Madness Buildup"), DISQUALIFY)

    def test_executor_tenacity_offsets_dot_more_than_spikes(self):
        ex, std = scoring.get("executor_sleep"), scoring.get("raider_charged")
        dot = pen(ex, "Taking Damage Causes Poison Buildup")
        spike = pen(ex, "Taking Damage Causes Frost Buildup")
        self.assertGreater(dot, pen(std, "Taking Damage Causes Poison Buildup"))
        self.assertGreater(dot, spike)
        self.assertGreater(pen(ex, "Taking Damage Causes Madness Buildup"), DISQUALIFY)
        self.assertLessEqual(pen(ex, "Taking Damage Causes Madness Buildup"), spike)

    def test_dregs_softens_non_rot_buildup_with_the_shared_shape(self):
        dregs, std = scoring.get("raider_dregs"), scoring.get("raider_charged")
        curses = [f"Taking Damage Causes {a} Buildup" for a in ("Poison", "Blood Loss", "Frost")]
        curses.append("Poison Buildup When Below Max HP")
        ratios = {pen(dregs, c) / pen(std, c) for c in curses}
        self.assertEqual(len(ratios), 1)
        self.assertTrue(0.5 <= ratios.pop() < 1)


if __name__ == "__main__":
    unittest.main()
