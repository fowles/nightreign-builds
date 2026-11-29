"""Tests for the joint six-slot local search (scripts/scoring/local.py).

Each case runs local search on one committed build-file run and vessel, and
checks it meets every requirement and scores at least the stored top loadout
(found by the split search).

Run: uv run -m unittest tests.test_local_search -v
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import scoring  # noqa: E402
from scoring.cli import parser  # noqa: E402
from scoring.local import local_search  # noqa: E402

# (build file, variant, vessel): one per search feature worth covering.
CASES = [
    ("wylder-skill", "default", "Wylder's Urn"),  # fixed normal side, deep-only curse cap
    ("guardian-guard-tank", "1 curse", "Guardian's Urn"),  # six-relic curse cap
    ("ironeye-isa", "4 ISA", "Ironeye's Chalice"),  # count requirement via shortfall
]


def stored_top(name, variant, vessel):
    b = json.loads((ROOT / "builds" / f"{name}.json").read_text())
    run = next(r for r in b["runs"] if r["variant"] == variant)
    lo = next(lo for lo in b["loadouts"]
              if lo["variant"] == variant and lo["vessel"] == vessel and lo.get("rank", 1) == 1)
    return run, lo


class LocalSearchTest(unittest.TestCase):
    def test_matches_or_beats_split_search(self):
        relics = scoring.load_relics()
        for name, variant, vessel in CASES:
            with self.subTest(build=name, variant=variant, vessel=vessel):
                run, lo = stored_top(name, variant, vessel)
                cls = scoring.config_class(Path(run["script"]).stem)
                args = parser(cls).parse_args(run["args"])
                build = cls.from_args(args)
                normal, deep = build.vessels[vessel]
                opts = build.search_opts(args, relics, normal, deep)
                res = local_search(build, relics, normal, deep, opts)
                self.assertTrue(res, "no feasible loadout")
                total, n, d = res[0]
                six = list(n) + list(d)
                self.assertEqual(build.broken(six), [])
                self.assertEqual(len({r.id for r in six}), 6)
                for slots, colors in ((n, normal), (d, deep)):
                    self.assertTrue(all(r.fits(c) for r, c in zip(slots, colors)))
                self.assertAlmostEqual(total, build.score(six), places=6)
                self.assertGreaterEqual(total, lo["score"]["total"] - 0.01)
                # Ranked best first, all distinct.
                self.assertEqual([t for t, _, _ in res], sorted((t for t, _, _ in res), reverse=True))
                self.assertEqual(len({frozenset(r.id for r in a + b) for _, a, b in res}), len(res))


if __name__ == "__main__":
    unittest.main()
