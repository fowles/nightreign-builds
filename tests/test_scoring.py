"""Tests for the shared scoring engine (scripts/scoring) and build configs.

Run: uv run -m unittest tests.test_scoring -v
"""
import json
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


if __name__ == "__main__":
    unittest.main()
