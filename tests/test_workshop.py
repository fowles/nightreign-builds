"""Tests for the build-file format and the workshop server.

Run: python3 -I -m unittest discover -s tests
"""
import argparse
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import buildfile  # noqa: E402
from workshop import data, server  # noqa: E402


class R:
    def __init__(self, rid):
        self.id = rid


def fake_breakdown(relics):
    return {"damage": 1.0, "sustain": 2.0, "utility": 0.5, "penalties": -0.25 * len(relics)}


def collect(path, variant, ids, argv=("prog",)):
    ap = argparse.ArgumentParser()
    buildfile.add_args(ap)
    args = ap.parse_args(["--json", str(path)] + (["--json-variant", variant] if variant else []))
    out = buildfile.Collector(args, "Raider")
    n = [R(i) for i in ids[:3]]
    d = [R(i) for i in ids[3:]]
    with mock.patch.object(sys, "argv", list(argv)):
        out.add("Raider's Urn", "RGG", "RGG", [(10.0, n, d)], fake_breakdown)
        out.write()
    return json.loads(path.read_text())


class BuildFileTest(unittest.TestCase):
    def test_writes_loadout_with_score_parts(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = collect(Path(tmp) / "x.json", None, ["R00001", "R00002", "R00003", "R00004", "R00005", "R00006"])
        self.assertEqual(b["format"], 1)
        self.assertEqual(b["nightfarer"], "Raider")
        lo = b["loadouts"][0]
        self.assertEqual(lo["normal"], ["R00001", "R00002", "R00003"])
        self.assertEqual(lo["deep"], ["R00004", "R00005", "R00006"])
        self.assertEqual(lo["score"], {"damage": 1.0, "sustain": 2.0, "utility": 0.5, "penalties": -1.5, "total": 2.0})

    def test_variant_replaces_only_itself(self):
        ids = ["R00001", "R00002", "R00003", "R00004", "R00005", "R00006"]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "x.json"
            collect(p, "a", ids)
            collect(p, "b", ids)
            b = collect(p, "a", ids)
        self.assertEqual([r["variant"] for r in b["runs"]], ["b", "a"])
        self.assertEqual(sorted(lo["variant"] for lo in b["loadouts"]), ["a", "b"])

    def test_script_args_drop_json_flags(self):
        got = buildfile._script_args(["--build", "isa", "--json", "x.json", "--json-variant=v", "--min-isa", "4"])
        self.assertEqual(got, ["--build", "isa", "--min-isa", "4"])


class VesselTest(unittest.TestCase):
    def test_character_vessels_and_grails(self):
        vs = {v["name"]: v for v in data.load_vessels("Duchess")}
        self.assertEqual((vs["Duchess' Chalice"]["normal"], vs["Duchess' Chalice"]["deep"]), ("BYW", "RBY"))
        self.assertIn("Forgotten Duchess' Goblet", vs)  # "(Forsaken Hollows)" stripped
        self.assertEqual(vs["Scadutree Grail"]["normal"], "RRR")

    def test_unverified_colors_flagged(self):
        vs = {v["name"]: v for v in data.load_vessels("Executor")}
        self.assertTrue(vs["Decrepit Executor's Goblet"]["unverified"])
        self.assertFalse(vs["Executor's Chalice"]["unverified"])


LOADOUT = {"vessel": "Raider's Urn", "normal_colors": "RGG", "deep_colors": "RGG",
           "normal": ["R00001", None, "R00003"], "deep": [None, None, None]}


class SavedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.patch = mock.patch.object(data, "SAVED", Path(self.tmp.name) / "saved")
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_round_trip(self):
        bid, err = data.save_build({"name": "My Test Build", "nightfarer": "Raider", "loadout": LOADOUT})
        self.assertIsNone(err)
        self.assertEqual(bid, "saved:my-test-build")
        saved = [b for b in data._read_builds(data.SAVED, "saved")]
        self.assertEqual(saved[0]["loadouts"][0]["normal"], ["R00001", None, "R00003"])
        self.assertEqual(saved[0]["loadouts"][0]["id"], "saved:my-test-build#0")

    def test_no_silent_overwrite(self):
        data.save_build({"name": "dup", "nightfarer": "Raider", "loadout": LOADOUT})
        _, err = data.save_build({"name": "dup", "nightfarer": "Raider", "loadout": LOADOUT})
        self.assertIn("already exists", err)
        _, err = data.save_build({"name": "dup", "nightfarer": "Raider", "loadout": LOADOUT}, overwrite=True)
        self.assertIsNone(err)

    def test_rejects_bad_input(self):
        bad = dict(LOADOUT, normal=["R1", None, None])
        self.assertIn("bad relic id", data.save_build({"name": "x", "nightfarer": "Raider", "loadout": bad})[1])
        self.assertIn("nightfarer", data.save_build({"name": "x", "nightfarer": "Nobody", "loadout": LOADOUT})[1])
        self.assertIn("name", data.save_build({"name": "  ", "nightfarer": "Raider", "loadout": LOADOUT})[1])

    def test_delete_rejects_paths(self):
        self.assertFalse(data.delete_saved("../mfk-relicdb"))


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def get(self, path):
        with urllib.request.urlopen(self.base + path) as r:
            return r.status, r.headers.get("Content-Type"), r.read()

    def test_relics(self):
        _, ctype, body = self.get("/api/relics")
        relics = json.loads(body)
        self.assertIn("json", ctype)
        self.assertGreater(len(relics), 100)
        r = relics[0]
        self.assertTrue({"id", "name", "color", "kind", "effects", "unverified"} <= set(r))
        self.assertTrue({"text", "curse", "family", "tier", "tag", "dormant"} <= set(r["effects"][0]))

    def test_index_and_static(self):
        _, ctype, body = self.get("/")
        self.assertIn("text/html", ctype)
        self.assertIn(b"app.js", body)

    def test_static_cannot_escape(self):
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self.get("/../../mfk-relicdb.json")
        self.assertEqual(cm.exception.code, 404)
        with self.assertRaises(urllib.error.HTTPError):
            self.get("/%2e%2e/%2e%2e/mfk-relicdb.json")

    def test_markdown(self):
        _, ctype, body = self.get("/api/md/raider-charged-sustain")
        self.assertIn("markdown", ctype)
        self.assertTrue(body.startswith(b"# "))


class GeneratedBuildsTest(unittest.TestCase):
    """Every committed build file refers to active relics that fit their slots."""

    def test_build_files(self):
        relics = {r["id"]: r for r in data.load_relics()}
        files = sorted(data.BUILDS.glob("*.json"))
        self.assertTrue(files, "no build files; run scripts/regen_builds.py")
        for path in files:
            b = json.loads(path.read_text())
            self.assertEqual(b["format"], 1, path.name)
            for lo in b["loadouts"]:
                for side, kind in (("normal", "standard"), ("deep", "deep")):
                    for color, rid in zip(lo[side + "_colors"], lo[side]):
                        r = relics.get(rid)
                        self.assertIsNotNone(r, f"{path.name}: {rid} not active")
                        self.assertEqual(r["kind"], kind, f"{path.name}: {rid}")
                        self.assertTrue(color == "W" or color == r["color"], f"{path.name}: {rid} in {color}")


if __name__ == "__main__":
    unittest.main()
