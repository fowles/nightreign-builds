"""Tests for the build-file format and the workshop server.

Run: uv run -m unittest discover -s tests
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

    def test_script_args_drop_jobs(self):
        got = buildfile._script_args(["--max-curses", "1", "--jobs", "4", "--jobs=2", "--top", "1"])
        self.assertEqual(got, ["--max-curses", "1", "--top", "1"])


class VesselTest(unittest.TestCase):
    def test_character_vessels_and_grails(self):
        vs = {v["name"]: v for v in data.load_vessels("Duchess")}
        self.assertEqual((vs["Duchess' Chalice"]["normal"], vs["Duchess' Chalice"]["deep"]), ("BYW", "RBY"))
        self.assertIn("Forgotten Duchess' Goblet", vs)
        self.assertEqual(vs["Scadutree Grail"]["normal"], "RRR")
        self.assertEqual(len(vs), 11)
        self.assertNotIn("Guardian's Urn", vs)

    def test_vessels_match_game_data(self):
        # Colors the game data settled where wiki.gg and Fextralife disagreed.
        vs = {v["name"]: (v["normal"], v["deep"]) for v in data.load_vessels("Undertaker")}
        self.assertEqual(vs["Sealed Undertaker's Urn"], ("GGB", "YRR"))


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

    def post(self, path, obj):
        req = urllib.request.Request(self.base + path, data=json.dumps(obj).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())

    def build_loadout(self, name, vessel=None):
        builds = {b["id"]: b for b in json.loads(self.get("/api/builds")[2])}
        b = builds[f"script:{name}"]
        lo = next(x for x in b["loadouts"] if vessel is None or x["vessel"] == vessel)
        return b, lo

    def test_builds_carry_scorer(self):
        b, lo = self.build_loadout("ironeye-isa")
        self.assertEqual(lo["scorer"]["config"], "ironeye")
        self.assertEqual(lo["scorer"]["params"]["build"], "isa")

    def test_score_matches_build_file(self):
        _, lo = self.build_loadout("raider-charged-sustain")
        got = self.post("/api/score", {"scorer": lo["scorer"], "loadout": lo})
        self.assertAlmostEqual(got["total"], lo["score"]["total"], delta=0.01)
        for k in ("damage", "sustain", "utility", "penalties"):
            self.assertAlmostEqual(got[k], lo["score"][k], delta=0.01)
        self.assertTrue(got["rally"])
        self.assertEqual(got["broken"], [])
        self.assertIn("Physical Attack Up", got["stacking"])
        self.assertIn("Increased Maximum HP", got["stacking"])
        self.assertEqual(got["rally_pair"], [1, 2])

    def test_score_handles_empty_and_unknown(self):
        _, lo = self.build_loadout("raider-charged-sustain")
        lo = dict(lo, normal=[lo["normal"][0], None, "R99999"])
        got = self.post("/api/score", {"scorer": lo["scorer"], "loadout": lo})
        self.assertEqual(got["unknown"], ["R99999"])
        self.assertIn("total", got)

    def test_score_reports_misfit_and_duplicates(self):
        _, lo = self.build_loadout("raider-charged-sustain", "Raider's Goblet")  # normal R B Y
        n = lo["normal"]
        lo = dict(lo, normal=[n[1], n[1], n[2]])  # a Blue relic in the Red slot, twice
        got = self.post("/api/score", {"scorer": lo["scorer"], "loadout": lo})
        self.assertEqual(got["misfit"], [n[1]])
        self.assertEqual(got["duplicates"], [n[1]])

    def test_score_reports_broken_requirements(self):
        _, lo = self.build_loadout("undertaker-successive-curved")
        relics = {r["id"]: r for r in json.loads(self.get("/api/relics")[2])}
        strip = lambda ids: [None if i and any(e["dormant"] for e in relics[i]["effects"]) else i for i in ids]  # noqa: E731
        lo = dict(lo, normal=strip(lo["normal"]), deep=strip(lo["deep"]))
        got = self.post("/api/score", {"scorer": lo["scorer"], "loadout": lo})
        self.assertIn("Curved Swords Dormant Power", got["broken"])

    def test_candidates_delta(self):
        _, lo = self.build_loadout("raider-charged-sustain")
        current = lo["deep"][0]
        got = self.post("/api/score/candidates", {"scorer": lo["scorer"], "loadout": lo,
                                                  "slot": {"side": "deep", "i": 0}, "ids": [current, "R00128"]})
        self.assertAlmostEqual(got["base"]["total"], lo["score"]["total"], delta=0.01)
        self.assertEqual(got["deltas"][current], {k: 0 for k in got["deltas"][current]})
        d = got["deltas"]["R00128"]
        self.assertEqual(set(d), {"total", "damage", "sustain", "utility", "penalties"})
        parts = d["damage"] + d["sustain"] + d["utility"] + d["penalties"]
        self.assertAlmostEqual(parts, d["total"], delta=1e-3)

    def test_scorers_for_nightfarer(self):
        got = json.loads(self.get("/api/scorers?nightfarer=Ironeye")[2])
        builds = sorted(s["scorer"]["params"]["build"] for s in got)
        self.assertEqual(builds, ["affinity", "isa", "poison"])
        self.assertTrue(all(s["label"] for s in got))

    def test_two_scorers_interleaved(self):
        _, raider = self.build_loadout("raider-charged-sustain")
        _, iron = self.build_loadout("ironeye-poison")
        first = self.post("/api/score", {"scorer": raider["scorer"], "loadout": raider})["total"]
        self.post("/api/score", {"scorer": iron["scorer"], "loadout": iron})
        self.assertEqual(self.post("/api/score", {"scorer": raider["scorer"], "loadout": raider})["total"], first)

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


class ScoringApiTest(unittest.TestCase):
    """Bad input becomes ScoreError (HTTP 400), and DB edits reach cached Builds."""

    def setUp(self):
        from workshop import scoring_api
        self.api = scoring_api
        b = json.loads((data.BUILDS / "raider-charged-sustain.json").read_text())
        self.lo = b["loadouts"][0]
        self.scorer = b["runs"][0]["scorer"]

    def test_bad_params_are_score_errors(self):
        for scorer in ({"config": "undertaker_successive", "params": {"weapon": "nope"}},
                       {"config": "guardian_poke", "params": {"min_isa": "2"}},
                       {"config": "raider_charged", "params": {"nonsense": 1}},
                       {"config": "nope", "params": {}}):
            with self.subTest(scorer=scorer), self.assertRaises(self.api.ScoreError):
                self.api.score(scorer, self.lo)

    def test_bad_loadouts_are_score_errors(self):
        bad = [
            "not a dict",
            dict(self.lo, normal=[["R00001"], None, None]),
            dict(self.lo, normal=[None]),
            dict(self.lo, normal_colors="R"),
        ]
        for lo in bad:
            with self.subTest(loadout=lo), self.assertRaises(self.api.ScoreError):
                self.api.score(self.scorer, lo)
        with self.assertRaises(self.api.ScoreError):
            self.api.candidates(self.scorer, dict(self.lo, normal=[None]), {"side": "normal", "i": 0}, ["R00001"])
        with self.assertRaises(self.api.ScoreError):
            self.api.candidates(self.scorer, self.lo, {"side": "normal", "i": 0}, {"R00001": 1})

    def test_unparseable_legacy_run_has_no_scorer(self):
        from scoring.cli import scorer_from_run
        for args in ([], ["--build", "nope"]):
            with self.subTest(args=args), self.assertRaises(KeyError):
                scorer_from_run({"script": "scripts/ironeye.py", "args": args})
        self.assertIsNone(self.api.loadout_scorer({"runs": [{"variant": None, "script": "scripts/ironeye.py", "args": []}]},
                                                  {"variant": None}))

    def test_db_edit_reaches_cached_builds(self):
        import copy

        import scoring
        from scoring.relics import Relic
        before = self.api.score(self.scorer, self.lo)["total"]
        rid = self.lo["deep"][0]
        raw = json.loads(data.DB.read_text())
        edited = []
        for r in raw["relics"]:
            if r["status"] != "active":
                continue
            r = copy.deepcopy(r)
            if r["relic_id"] == rid:
                r["relic"]["effects"] = [{"text": "Physical Attack Up +4", "curse": None}]
            edited.append(Relic(r))
        with mock.patch.object(scoring, "load_relics", lambda: edited), \
             mock.patch.object(self.api.scoring, "load_relics", lambda: edited):
            after = self.api.score(self.scorer, self.lo)["total"]
            fresh = scoring.get("raider_charged").score([r for r in edited if r.id in self.lo["normal"] + self.lo["deep"]])
        self.assertNotAlmostEqual(before, after, places=3)
        self.assertAlmostEqual(after, fresh, places=4)
        self.api.score(self.scorer, self.lo)  # back on the real DB


class ServerErrorTest(unittest.TestCase):
    def test_bad_score_request_is_400_json(self):
        httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            url = f"http://127.0.0.1:{httpd.server_address[1]}/api/score"
            req = urllib.request.Request(url, data=json.dumps({"scorer": {"config": "guardian_poke", "params": {"min_isa": "2"}},
                                                               "loadout": "x"}).encode(), method="POST")
            with self.assertRaises(urllib.error.HTTPError) as cm:
                urllib.request.urlopen(req)
            self.assertEqual(cm.exception.code, 400)
            self.assertIn("error", json.loads(cm.exception.read()))
            cm.exception.close()
        finally:
            httpd.shutdown()
            httpd.server_close()
