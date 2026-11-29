"""Tests for scripts/build_lexicon.py.

Run: uv run -m unittest tests.test_lexicon -v
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_lexicon as bl  # noqa: E402

SOURCE = {"repo": "r", "commit": "c", "game_files_date": "2025-12-29"}


def row(text, relic_type="Both", curse="0", category="Attack Power", stacking="1"):
    return {"EffectDescription": text, "RelicType": relic_type, "Curse": curse,
            "EffectCategory": category, "SelfStacking": stacking}


def fixed(*texts):
    return [{"name": "Some Remembrance", "color": "Red", "kind": "standard",
             "effects": [{"text": t, "curse": None} for t in texts]}]


NO_PATCHES = {"add": [], "replace": []}


def build(reliquary, names=None, fixed_relics=(), patches=NO_PATCHES):
    names = set(names) if names is not None else {r["EffectDescription"] for r in reliquary}
    return bl.build(reliquary, names, list(fixed_relics), patches, SOURCE)


def by_text(lex):
    return {e["text"]: e for e in lex["effects"]}


class BuildTest(unittest.TestCase):
    def test_rollable_rows_map_kind_and_curse(self):
        lex = build([row("A", "Standard"), row("B", "Depth Of Night"), row("C", "Both"),
                     row("Continuous HP Loss", "Depth Of Night", curse="1")])
        e = by_text(lex)
        self.assertEqual((e["A"]["kind"], e["B"]["kind"], e["C"]["kind"]),
                         ("standard", "deep", "both"))
        self.assertEqual(lex["curses"], ["Continuous HP Loss"])
        self.assertNotIn("Continuous HP Loss", e)
        self.assertTrue(e["A"]["rollable"])
        self.assertEqual(e["A"]["source"], "game")
        self.assertEqual(e["A"]["self_stacking"], 1)

    def test_nightfarer_from_tag(self):
        e = by_text(build([row("[Wylder] Character Skill inflicts Blood Loss"), row("Vigor +1")]))
        self.assertEqual(e["[Wylder] Character Skill inflicts Blood Loss"]["nightfarer"], "Wylder")
        self.assertIsNone(e["Vigor +1"]["nightfarer"])

    def test_text_not_in_effect_names_fails(self):
        with self.assertRaisesRegex(ValueError, "Vigor"):
            build([row("Vigor +1")], names=set())

    def test_fixed_only_effects_included(self):
        lex = build([row("Vigor +1")], names={"Vigor +1", "Switching Weapons Boosts Attack Power"},
                    fixed_relics=fixed("Switching Weapons Boosts Attack Power", "Vigor +1"))
        e = by_text(lex)["Switching Weapons Boosts Attack Power"]
        self.assertFalse(e["rollable"])
        self.assertEqual(e["kind"], "standard")
        self.assertIsNone(e["self_stacking"])
        self.assertTrue(by_text(lex)["Vigor +1"]["rollable"])

    def test_fixed_text_unknown_fails(self):
        with self.assertRaisesRegex(ValueError, "Made Up Effect"):
            build([row("Vigor +1")], fixed_relics=fixed("Made Up Effect"))

    def test_patch_add_and_replace(self):
        patches = {
            "add": [{"text": "New Effect", "kind": "both", "category": "Character-Specific",
                     "evidence": "seen"}],
            "replace": [{"old": "Old Wording", "new": "New Wording", "evidence": "seen"}],
        }
        lex = build([row("Old Wording", "Standard", category="Character-Specific")],
                    patches=patches)
        e = by_text(lex)
        self.assertNotIn("Old Wording", e)
        self.assertEqual(e["New Effect"]["source"], "patch")
        self.assertEqual(e["New Wording"]["source"], "patch")
        self.assertEqual(e["New Wording"]["kind"], "standard")
        self.assertEqual(e["New Wording"]["category"], "Character-Specific")

    def test_patch_texts_satisfy_fixed_relics(self):
        patches = {"add": [{"text": "New Effect", "kind": "standard", "category": "x",
                            "evidence": "seen"}], "replace": []}
        build([row("Vigor +1")], fixed_relics=fixed("New Effect"), patches=patches)

    def test_replace_unknown_old_fails(self):
        patches = {"add": [], "replace": [{"old": "Nope", "new": "X", "evidence": "e"}]}
        with self.assertRaisesRegex(ValueError, "Nope"):
            build([row("Vigor +1")], patches=patches)

    def test_output_sorted_and_deterministic(self):
        rows = [row("Zeta"), row("Alpha"), row("Mid"), row("B curse", curse="1"),
                row("A curse", curse="1")]
        a, b = build(rows), build(list(reversed(rows)))
        self.assertEqual(json.dumps(a), json.dumps(b))
        self.assertEqual([e["text"] for e in a["effects"]], ["Alpha", "Mid", "Zeta"])
        self.assertEqual(a["curses"], ["A curse", "B curse"])
        self.assertEqual(a["source"], SOURCE)


class CheckTest(unittest.TestCase):
    def fake_fetch(self, path):
        if path.endswith(".json"):
            return json.dumps([row("Vigor +1")]).encode()
        return "﻿ID,Text,Source\n1,Vigor +1,Base\n".encode()

    def test_check_detects_stale(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "lexicon.json"
            fixed_path = Path(d) / "fixed.json"
            patches_path = Path(d) / "patches.json"
            fixed_path.write_text(json.dumps({"relics": []}))
            patches_path.write_text(json.dumps(NO_PATCHES))
            argv = ["--out", str(out), "--fixed", str(fixed_path), "--patches", str(patches_path)]
            with mock.patch.object(bl, "fetch", self.fake_fetch):
                self.assertEqual(bl.main(argv), 0)  # writes
                self.assertEqual(bl.main([*argv, "--check"]), 0)
                out.write_text("{}\n")
                self.assertEqual(bl.main([*argv, "--check"]), 1)


if __name__ == "__main__":
    unittest.main()
