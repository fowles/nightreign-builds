"""Tests for the shared scoring engine (scripts/scoring) and build configs.

Run: uv run -m unittest tests.test_scoring -v
"""
import json
import os
import random
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import scoring  # noqa: E402
from scoring.damage import coverage_slices, damage_points  # noqa: E402
from scoring.model import Pct  # noqa: E402

PARTS = ("damage", "sustain", "utility", "penalties")
N_RANDOM = 300


def active_ids():
    data = json.loads((ROOT / "mfk-relicdb.json").read_text())
    std = [r["relic_id"] for r in data["relics"] if r["status"] == "active" and r["relic"]["kind"] == "standard"]
    deep = [r["relic_id"] for r in data["relics"] if r["status"] == "active" and r["relic"]["kind"] == "deep"]
    return std, deep


def random_loadouts(n=N_RANDOM, seed=0):
    """Legal-kind six-relic loadouts (colors ignored; scoring doesn't look at slots)."""
    rng = random.Random(seed)
    std, deep = active_ids()
    return [rng.sample(std, 3) + rng.sample(deep, 3) for _ in range(n)]


def legacy_scores(script, args, loadouts):
    proc = subprocess.run(
        [sys.executable, "-I", str(ROOT / "tests" / "legacy_score.py"), script, *args],
        input=json.dumps({"loadouts": loadouts}), capture_output=True, text=True, cwd=ROOT,
    )
    if proc.returncode:
        raise AssertionError(proc.stderr)
    return json.loads(proc.stdout)


class ParityMixin:
    """Compare a config with its legacy script on random loadouts."""

    def assert_parity(self, config, params, script, args, loadouts=None):
        loadouts = loadouts or random_loadouts()
        build = scoring.get(config, **params)
        relics = {r.id: r for r in scoring.load_relics()}
        old = legacy_scores(script, args, loadouts)
        for ids, want in zip(loadouts, old):
            got = build.breakdown([relics[i] for i in ids])
            for k in PARTS:
                self.assertAlmostEqual(got[k], want[k], places=6, msg=f"{config} {params} {ids} {k}")


class DamageModelTest(unittest.TestCase):
    def test_coverage_slices_match_rc_formula(self):
        import raider_charged as rc  # legacy module, unpatched in this process

        cov = dict(rc.COVERAGE)
        cases = [
            [],
            [Pct(0, "damage", "all", 12)],
            [Pct(0, "damage", "all", 12), Pct(0, "damage", "all", 20), Pct(0, "damage", "greataxe", 10)],
            [Pct(0, "damage", "skill", 15), Pct(0, "damage", "crit", 23), Pct(0, "damage", "colossal", 10)],
        ]
        for buffs in cases:
            self.assertAlmostEqual(damage_points(buffs, coverage_slices(cov)), rc.damage_points(buffs), places=9)


class RaiderChargedTest(ParityMixin, unittest.TestCase):
    def test_parity_raider_charged(self):
        self.assert_parity("raider_charged", {}, "raider_charged", [])

    def test_configs_isolated(self):
        relics = {r.id: r for r in scoring.load_relics()}
        ids = random_loadouts(1, seed=7)[0]
        loadout = [relics[i] for i in ids]
        a = scoring.get("raider_charged")
        before = a.breakdown(loadout)
        b = scoring.get("raider_charged")
        b.coverage = dict(b.coverage, skill=0.9)  # instance-level change must not leak
        b.breakdown(loadout)
        self.assertEqual(a.breakdown(loadout), before)
        self.assertEqual(scoring.get("raider_charged").breakdown(loadout), before)


class RaiderFamilyTest(ParityMixin, unittest.TestCase):
    def test_parity_duchess_twinblade(self):
        self.assert_parity("duchess_twinblade", {}, "duchess_twinblade", [])
        self.assert_parity("duchess_twinblade", {"twinblade": 0.7}, "duchess_twinblade", ["--twinblade", "0.7"])

    def test_parity_wylder_skill(self):
        self.assert_parity("wylder_skill", {}, "wylder_skill", [])
        self.assert_parity("wylder_skill", {"skill_share": 0.6, "bleed": 10.0}, "wylder_skill",
                           ["--skill-share", "0.6", "--bleed", "10"])

    def test_parity_raider_fists(self):
        self.assert_parity("raider_fists", {}, "raider_fists", [])

    def test_parity_undertaker_successive(self):
        for weapon in ("hammer", "dual", "twinblade", "curved", "fist"):
            with self.subTest(weapon=weapon):
                self.assert_parity("undertaker_successive", {"weapon": weapon}, "undertaker_successive",
                                   ["--weapon", weapon])


class GuardianTest(ParityMixin, unittest.TestCase):
    def test_parity_guardian_sustain(self):
        self.assert_parity("guardian_sustain", {}, "guardian_sustain", [])

    def test_parity_guardian_poke(self):
        self.assert_parity("guardian_poke", {}, "guardian_poke", [])
        self.assert_parity("guardian_poke", {"initial": 0.7}, "guardian_poke", ["--initial", "0.7"])


class AilmentTest(ParityMixin, unittest.TestCase):
    """Random loadouts rarely carry engine curses, so also score curse-heavy ones."""

    def curse_loadouts(self, n=150, seed=3):
        rng = random.Random(seed)
        data = json.loads((ROOT / "mfk-relicdb.json").read_text())
        act = [r for r in data["relics"] if r["status"] == "active"]
        std = [r["relic_id"] for r in act if r["relic"]["kind"] == "standard"]  # standard relics carry no curses
        deep = [r["relic_id"] for r in act if r["relic"]["kind"] == "deep" and sum(bool(e["curse"]) for e in r["relic"]["effects"]) >= 2]
        return [rng.sample(std, 3) + rng.sample(deep, 3) for _ in range(n)]

    def test_parity_executor_sleep(self):
        self.assert_parity("executor_sleep", {}, "executor_sleep", [])
        self.assert_parity("executor_sleep", {}, "executor_sleep", [], self.curse_loadouts())

    def test_parity_raider_dregs(self):
        self.assert_parity("raider_dregs", {}, "raider_dregs", [])
        self.assert_parity("raider_dregs", {}, "raider_dregs", [], self.curse_loadouts())
        dregs = [ids[:2] + ["R00844"] + ids[3:] for ids in self.curse_loadouts(seed=4) if "R00844" not in ids]
        self.assert_parity("raider_dregs", {}, "raider_dregs", [], dregs)


class SliceTest(ParityMixin, unittest.TestCase):
    def ironeye_loadouts(self):
        """Random loadouts plus ones built around Ironeye's engine relics (starting poison, ISA, switch)."""
        rng = random.Random(5)
        relics = scoring.load_relics()
        key = scoring.get("ironeye", build="poison").is_key
        std = [r.id for r in relics if r.kind == "standard"]
        deep = [r.id for r in relics if r.kind == "deep"]
        kstd = [r.id for r in relics if r.kind == "standard" and key(r)]
        kdeep = [r.id for r in relics if r.kind == "deep" and key(r)]
        mixed = []
        for _ in range(200):
            n = rng.sample(kstd, 2) + rng.sample([i for i in std if i not in kstd], 1)
            d = rng.sample(kdeep, 2) + rng.sample([i for i in deep if i not in kdeep], 1)
            mixed.append(n + d)
        return random_loadouts(150) + mixed

    def test_parity_ironeye(self):
        loadouts = self.ironeye_loadouts()
        for build in ("poison", "isa", "affinity"):
            with self.subTest(build=build):
                self.assert_parity("ironeye", {"build": build}, "ironeye", ["--build", build], loadouts)
        self.assert_parity("ironeye", {"build": "affinity", "switch_add": 20.0}, "ironeye",
                           ["--build", "affinity", "--switch-add", "20"], loadouts)


    def test_parity_revenant_incant(self):
        rng = random.Random(6)
        relics = scoring.load_relics()
        # Random loadouts plus ones heavy in incantation buffs and converters.
        hot = lambda r: any(f.startswith(("Improved", "Changes compatible armament's incantation")) or "Attack Power Up" in f  # noqa: E731
                            or "FP" in f for f, _, _ in r.parsed)
        std = [r.id for r in relics if r.kind == "standard" and hot(r)]
        deep = [r.id for r in relics if r.kind == "deep" and hot(r)]
        loadouts = random_loadouts(150) + [rng.sample(std, 3) + rng.sample(deep, 3) for _ in range(200)]
        for build in ("general", "oflame", "dragonfire", "lightning", "beast", "holy"):
            with self.subTest(build=build):
                self.assert_parity("revenant_incant", {"build": build}, "revenant_incant", ["--build", build], loadouts)
        self.assert_parity("revenant_incant", {"build": "general", "rally": 1.0}, "revenant_incant",
                           ["--build", "general", "--rally", "1"], loadouts)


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

    @unittest.skipUnless(os.environ.get("SLOW"), "full-size search (~1 min); set SLOW=1")
    def test_search_matches_build_file(self):
        """The new search finds the stored top loadout's score for one vessel."""
        from scoring.search import SearchOpts, search

        b = json.loads((ROOT / "builds" / "raider-charged-sustain.json").read_text())
        lo = next(x for x in b["loadouts"] if x["vessel"] == "Raider's Goblet")
        build = scoring.get("raider_charged")
        res = search(build, scoring.load_relics(), lo["normal_colors"], lo["deep_colors"], SearchOpts())
        self.assertAlmostEqual(res[0][0], lo["score"]["total"], delta=0.01)


if __name__ == "__main__":
    unittest.main()
