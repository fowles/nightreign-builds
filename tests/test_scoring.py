"""Tests for the shared scoring engine (scripts/scoring) and build configs.

Run: uv run -m unittest tests.test_scoring -v
"""
import json
import os
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import scoring  # noqa: E402
from scoring.damage import coverage_slices, damage_points  # noqa: E402
from scoring.model import Pct  # noqa: E402

PARTS = ("damage", "sustain", "utility", "penalties")


def random_loadout(seed):
    rng = random.Random(seed)
    relics = scoring.load_relics()
    std = [r for r in relics if r.kind == "standard"]
    deep = [r for r in relics if r.kind == "deep"]
    return rng.sample(std, 3) + rng.sample(deep, 3)


class DamageModelTest(unittest.TestCase):
    def test_coverage_slices_match_coverage_formula(self):
        """Slices reproduce CLAUDE.md's coverage formula:
        total = Π(1 + all-damage buffs) × [(1 − Σc) + Σ c × Π(1 + that scope's buffs)]."""
        cov = {"all": 1.0, "greataxe": 0.4, "colossal": 0.2, "skill": 0.15, "crit": 0.03}

        def formula(buffs):
            mult = {}
            for b in buffs:
                mult[b.scope] = mult.get(b.scope, 1.0) * (1 + b.size / 100)
            sub = [s for s in cov if s != "all"]
            narrow = 1 - sum(cov[s] for s in sub) + sum(cov[s] * mult.get(s, 1.0) for s in sub)
            return 0.4 * (mult.get("all", 1.0) * narrow - 1) * 100

        cases = [
            [],
            [Pct(0, "damage", "all", 12)],
            [Pct(0, "damage", "all", 12), Pct(0, "damage", "all", 20), Pct(0, "damage", "greataxe", 10)],
            [Pct(0, "damage", "skill", 15), Pct(0, "damage", "crit", 23), Pct(0, "damage", "colossal", 10)],
        ]
        for buffs in cases:
            self.assertAlmostEqual(damage_points(buffs, coverage_slices(cov)), formula(buffs), places=9)


class ConfigTest(unittest.TestCase):
    def test_every_config_loads(self):
        params = {"ironeye": {"build": "isa"}, "revenant_incant": {"build": "general"}}
        loadout = random_loadout(1)
        for name in scoring.CONFIGS:
            with self.subTest(config=name):
                parts = scoring.get(name, **params.get(name, {})).breakdown(loadout)
                self.assertEqual(set(parts), set(PARTS))

    def test_configs_isolated(self):
        loadout = random_loadout(7)
        a = scoring.get("raider_charged")
        before = a.breakdown(loadout)
        b = scoring.get("raider_charged")
        b.coverage = dict(b.coverage, skill=0.9)  # instance-level change must not leak
        b.breakdown(loadout)
        scoring.get("ironeye", build="poison").breakdown(loadout)
        self.assertEqual(a.breakdown(loadout), before)
        self.assertEqual(scoring.get("raider_charged").breakdown(loadout), before)

    def test_unknown_param_rejected(self):
        with self.assertRaises(TypeError):
            scoring.get("raider_charged", nonsense=1)


class GoldenTest(unittest.TestCase):
    """Every loadout in builds/*.json re-scores to its stored split with its run's scorer."""

    def test_golden_scores(self):
        from scoring.cli import scorer_from_run

        relics = {r.id: r for r in scoring.load_relics()}
        checked, skipped = 0, set()
        for path in sorted((ROOT / "builds").glob("*.json")):
            b = json.loads(path.read_text())
            runs = {r["variant"]: r for r in b["runs"]}
            for lo in b["loadouts"]:
                run = runs[lo["variant"]]
                try:
                    scorer = scorer_from_run(run)
                except KeyError:
                    skipped.add(run["script"])
                    continue
                build = scoring.get(scorer["config"], **scorer["params"])
                got = build.breakdown([relics[i] for i in lo["normal"] + lo["deep"] if i])
                for k in PARTS:
                    self.assertAlmostEqual(got[k], lo["score"][k], delta=0.01, msg=f"{path.name} {lo['variant']} {lo['vessel']} {k}")
                checked += 1
        self.assertGreater(checked, 0)
        if skipped:
            print(f"\n  golden: {checked} loadouts checked; not yet migrated: {sorted(skipped)}", file=sys.stderr)

    def test_scorer_from_run_legacy(self):
        from scoring.cli import scorer_from_run

        got = scorer_from_run({"script": "scripts/raider_charged.py", "args": ["--max-curses", "0"]})
        self.assertEqual(got, {"config": "raider_charged", "params": {}})
        stored = {"config": "raider_charged", "params": {}}
        self.assertEqual(scorer_from_run({"script": "x.py", "args": [], "scorer": stored}), stored)


class SearchTest(unittest.TestCase):
    def test_search_stable_ties(self):
        from scoring.search import SearchOpts, search

        build = scoring.get("raider_charged")
        relics = scoring.load_relics()
        opts = SearchOpts(per_slot=15, keep=200)
        a = search(build, relics, "RBY", "RBY", opts)
        b = search(build, relics, "RBY", "RBY", opts)
        ids = lambda res: [[r.id for r in n + d] for _, n, d in res[:50]]  # noqa: E731
        self.assertEqual(ids(a), ids(b))
        self.assertGreaterEqual(a[0][0], a[-1][0])

    def test_local_search_deterministic(self):
        from scoring.local import local_search
        from scoring.search import SearchOpts

        build = scoring.get("raider_charged")
        relics = scoring.load_relics()
        run = lambda: local_search(build, relics, "RBY", "RBY", SearchOpts(), seeds=3, kicks=1)  # noqa: E731
        ids = lambda res: [[r.id for r in n + d] for _, n, d in res[:50]]  # noqa: E731
        self.assertEqual(ids(run()), ids(run()))

    @unittest.skipUnless(os.environ.get("SLOW"), "full-size split search (~1 min); set SLOW=1")
    def test_split_search_never_beats_build_file(self):
        """The split search (--algo split) finds no better top loadout than the stored one (local search's)."""
        from scoring.search import SearchOpts, search

        b = json.loads((ROOT / "builds" / "raider-charged-sustain.json").read_text())
        lo = next(x for x in b["loadouts"] if x["vessel"] == "Raider's Goblet" and x.get("rank", 1) == 1)
        build = scoring.get("raider_charged")
        res = search(build, scoring.load_relics(), lo["normal_colors"], lo["deep_colors"], SearchOpts())
        self.assertLessEqual(res[0][0], lo["score"]["total"] + 0.01)


if __name__ == "__main__":
    unittest.main()


class RequirementTest(unittest.TestCase):
    def test_undertaker_reports_missing_glass_necklace(self):
        b = scoring.get("undertaker_successive")
        relics = {r.id: r for r in scoring.load_relics()}
        self.assertIn("Glass Necklace", b.broken([relics["R00823"]]))
        self.assertNotIn("Glass Necklace", b.broken([relics["R01931"]]))
        self.assertNotIn("Glass Necklace", scoring.get("undertaker_successive", no_necklace=True).broken([relics["R00823"]]))


def fake_relic(rid, *texts):
    from scoring.relics import Relic

    return Relic({"relic_id": rid, "relic": {"name": rid, "color": "Red", "kind": "standard", "flags": [],
                                              "effects": [{"text": t, "curse": None} for t in texts]}})


class StackingTest(unittest.TestCase):
    RALLY = "Partial HP Restoration upon Post-Damage Attacks"

    def sustain(self, *texts):
        b = scoring.get("guardian_sustain")
        return b.breakdown([fake_relic(f"X{i}", t) for i, t in enumerate(texts)])["sustain"]

    def test_rally_plus1_and_plus2_multiply(self):
        b = scoring.get("guardian_sustain")
        one, two = self.sustain(f"{self.RALLY} +1"), self.sustain(f"{self.RALLY} +2")
        pair = self.sustain(f"{self.RALLY} +1", f"{self.RALLY} +2")
        bars = 1.5 * 1.25 * 1.35
        expected = b.sustain([Pct(0, "heal", "self", bars)])
        self.assertAlmostEqual(pair, expected, places=6)
        self.assertGreater(pair, max(one, two))

    def test_base_rally_does_not_stack(self):
        self.assertAlmostEqual(self.sustain(self.RALLY, f"{self.RALLY} +2"), self.sustain(f"{self.RALLY} +2"))
        self.assertAlmostEqual(self.sustain(f"{self.RALLY} +1", f"{self.RALLY} +1"), self.sustain(f"{self.RALLY} +1"))

    def test_max_hp_copies_multiply(self):
        one = self.sustain("Increased Maximum HP")
        self.assertGreater(self.sustain("Increased Maximum HP", "Increased Maximum HP"), 2 * one)
