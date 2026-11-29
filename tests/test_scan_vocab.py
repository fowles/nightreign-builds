"""Tests for the scanner's lexicon vocabulary (scripts/scan_relics.py).

The scanner needs its PEP 723 dependencies, so this module is skipped by the stdlib run:
  uv run --with opencv-python-headless --with numpy --with tesserocr --with rapidfuzz \
      -m unittest tests.test_scan_vocab -v
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

try:
    import cv2  # noqa: F401
    import scan_relics as sr
except ImportError:  # stdlib-only test run
    sr = None

LEXICON = {
    "version": 1,
    "effects": [{"text": t} for t in (
        "Physical Attack Up +3",
        "Improved Attack Power with 3+ Great Spears Equipped",
        "Improved Attack Power with 3+ Katanas Equipped",
        "HP Restoration upon Bow Attacks",
        "Switching Weapons Boosts Attack Power",
    )],
    "curses": ["Continuous HP Loss"],
}
FIXED = [{"name": "Fell Omen Fetish", "color": "Blue", "kind": "standard",
          "effects": [{"text": "Switching Weapons Boosts Attack Power", "curse": None}]}]
RED_ICON = (100.0, 100.0, 100.0)  # B, G, R: R - B = 0, above the HP/FP split


def relic(name, *lines):
    return sr.RawRelic(name=name, icon_bgr=(0.0, 0.0, 0.0), name_conf=95.0, lines=[
        sr.Line(text=t, y=20 * i, blue=False, has_icon=True, icon_bgr=RED_ICON)
        for i, t in enumerate(lines)])


@unittest.skipIf(sr is None, "needs the scanner's dependencies (see module docstring)")
class VocabTest(unittest.TestCase):
    def setUp(self):
        self.vocab = sr.Vocab.from_lexicon(LEXICON, FIXED)

    def test_from_lexicon_contents(self):
        self.assertIn("Grand Burning Scene", self.vocab.names)
        self.assertIn("Fell Omen Fetish", self.vocab.names)
        self.assertEqual(self.vocab.name_attrs["Fell Omen Fetish"], ("Blue", "standard"))
        self.assertEqual(self.vocab.curses, ["Continuous HP Loss"])
        self.assertIn("Physical Attack Up +3", self.vocab.effects)

    def test_known_text_snaps(self):
        x = sr.build_relic(relic("Polished Burning Scene", "Physical Attack Up +3"), self.vocab)
        self.assertEqual(x["effects"], [{"text": "Physical Attack Up +3", "curse": None}])
        self.assertEqual(x["flags"], [])

    def test_unknown_family_member_is_flagged(self):
        raw = "Improved Attack Power with 3+ Great Katanas Equipped"
        before = list(self.vocab.effects)
        x = sr.build_relic(relic("Polished Burning Scene", raw), self.vocab)
        self.assertEqual(x["effects"][0]["text"], raw)
        self.assertIn(f"unverified_effect:{raw}", x["flags"])
        self.assertEqual(self.vocab.effects, before)

    def test_hp_fp_switch_uses_lexicon(self):
        x = sr.build_relic(relic("Polished Burning Scene", "FP Restoration upon Bow Attacks"),
                           self.vocab)
        self.assertEqual(x["effects"][0]["text"], "HP Restoration upon Bow Attacks")
        self.assertEqual(x["flags"], [])

    def wrapped(self, head, tail):
        raw = relic("Polished Burning Scene", head)
        raw.lines.append(sr.Line(text=tail, y=20, blue=False, has_icon=False))
        return sr.build_relic(raw, self.vocab)

    def test_wrapped_unseen_text_is_flagged(self):
        """A clean two-line reading of a text the lexicon lacks is not completed to the one
        lexicon text that starts the same way (review finding 1)."""
        x = self.wrapped("Improved Attack Power with 3+", "Great Katanas Equipped")
        raw = "Improved Attack Power with 3+ Great Katanas Equipped"
        self.assertEqual(x["effects"][0]["text"], raw)
        self.assertIn(f"unverified_effect:{raw}", x["flags"])

    def test_wrapped_garbled_tail_is_completed(self):
        x = self.wrapped("Improved Attack Power with 3+", "Gneat Spcnrs Equipped")
        self.assertEqual(x["effects"][0]["text"],
                         "Improved Attack Power with 3+ Great Spears Equipped")
        self.assertEqual(x["flags"], [])

    def test_repair_takes_lexicon_text(self):
        x = {"flags": ["unverified_effect:Physcal Atack Up +3"],
             "effects": [{"text": "Physcal Atack Up +3", "curse": None}]}
        old = {"effects": [{"text": "Physical Attack Up +3", "curse": None}]}
        fixed = sr.repair_from_previous(x, old, self.vocab)
        self.assertEqual(x["effects"][0]["text"], "Physical Attack Up +3")
        self.assertEqual(x["flags"], [])
        self.assertEqual(fixed, ["Physcal Atack Up +3 -> Physical Attack Up +3"])

    def test_repair_skips_text_outside_lexicon(self):
        """A previous DB text the lexicon lacks is not copied, and the flag stays
        (review finding 2)."""
        x = {"flags": ["unverified_effect:Physcal Atack Up +3"],
             "effects": [{"text": "Physcal Atack Up +3", "curse": None}]}
        old = {"effects": [{"text": "Physical Attack Up +9", "curse": None}]}
        self.assertEqual(sr.repair_from_previous(x, old, self.vocab), [])
        self.assertEqual(x["effects"][0]["text"], "Physcal Atack Up +3")
        self.assertEqual(x["flags"], ["unverified_effect:Physcal Atack Up +3"])

    def test_no_learn_vocab(self):
        self.assertFalse(hasattr(sr, "learn_vocab"))
        self.assertFalse(hasattr(sr.Vocab, "from_db"))


if __name__ == "__main__":
    unittest.main()
