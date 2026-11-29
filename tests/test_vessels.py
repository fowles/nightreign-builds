"""Tests for scripts/build_vessels.py.

Run: uv run -m unittest tests.test_vessels -v
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_vessels as bv  # noqa: E402

SOURCE = {"repo": "r", "commit": "c"}
COLOR = {"R": "Red", "B": "Blue", "Y": "Yellow", "G": "Green", "W": "White"}


def row(cid, character, normal, deep, name=None):
    r = {"chaliceID": str(cid), "character": character, "chalicename": name}
    for i, (n, d) in enumerate(zip(normal, deep), 1):
        r[f"standard{i}"], r[f"depth{i}"] = COLOR[n], COLOR[d]
    return r


class BuildTest(unittest.TestCase):
    def test_names_come_from_id_order_not_the_export(self):
        got = bv.build([row(6005, "Revenant", "RRY", "RRY", "Decrepit Raider's Goblet"),
                        row(9002, "Scholar", "RBW", "RYY")], SOURCE)
        named = {v["name"]: v for v in got["vessels"]}
        self.assertEqual(named["Decrepit Revenant's Goblet"]["normal"], "RRY")
        self.assertEqual(named["Scholar's Chalice"]["chalice_id"], 9002)

    def test_possessive_for_names_ending_in_s(self):
        got = bv.build([row(4000, "Duchess", "RBB", "RBB")], SOURCE)
        self.assertEqual(got["vessels"][0]["name"], "Duchess' Urn")

    def test_grails_added_for_everyone(self):
        grails = [v for v in bv.build([], SOURCE)["vessels"] if v["nightfarer"] is None]
        self.assertEqual({v["name"]: v["normal"] for v in grails},
                         {"Sacred Erdtree Grail": "YYY", "Spirit Shelter Grail": "GGG",
                          "Giant's Cradle Grail": "BBB", "Scadutree Grail": "RRR"})

    def test_rejects_unknown_layout(self):
        with self.assertRaises(ValueError):
            bv.build([row(1007, "Wylder", "RRR", "RRR")], SOURCE)
        bad = row(1000, "Wylder", "RRR", "RRR")
        bad["depth2"] = "Purple"
        with self.assertRaises(ValueError):
            bv.build([bad], SOURCE)

    def test_committed_file_loads_for_every_nightfarer(self):
        from scoring.vessels import load_vessels
        for nf in ("Wylder", "Guardian", "Ironeye", "Duchess", "Raider",
                   "Revenant", "Recluse", "Executor", "Scholar", "Undertaker"):
            self.assertEqual(len(load_vessels(nf)), 11, nf)
        with self.assertRaises(KeyError):
            load_vessels("Nobody")


if __name__ == "__main__":
    unittest.main()
