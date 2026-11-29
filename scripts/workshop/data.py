"""Load the relic inventory, vessels, markdown builds and saved builds.

Everything is read from the repo on each call that needs it, so edits to the
DB, vessels or build files show up without restarting the server.
"""
import json
import re
from pathlib import Path

from scoring import vessels as scoring_vessels

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "mfk-relicdb.json"
BUILDS = ROOT / "builds"
SAVED = BUILDS / "saved"

NIGHTFARERS = [
    "Wylder", "Guardian", "Ironeye", "Duchess", "Raider",
    "Revenant", "Recluse", "Executor", "Scholar", "Undertaker",
]
COLORS = set("RGBYW")
TIER_RE = re.compile(r"^(.*?) \+(\d+)$")
DORMANT_RE = re.compile(r"^Dormant Power Helps Discover (.+)$")
TAG_RE = re.compile(r"^\[(\w+)\] ")


def family(text):
    """(family, tier): an effect's text with any trailing " +N" split off."""
    m = TIER_RE.match(text)
    return (m.group(1), int(m.group(2))) if m else (text, 0)


# ---------------------------------------------------------------- relics

def load_relics():
    """Active relics, flattened for the client."""
    data = json.loads(DB.read_text())
    out = []
    for raw in data["relics"]:
        if raw["status"] != "active":
            continue
        r = raw["relic"]
        effects = []
        for e in r["effects"]:
            fam, tier = family(e["text"])
            tag = TAG_RE.match(e["text"])
            dormant = DORMANT_RE.match(e["text"])
            effects.append({
                "text": e["text"],
                "curse": e["curse"],
                "family": fam,
                "tier": tier,
                "tag": tag.group(1) if tag else None,
                "dormant": dormant.group(1) if dormant else None,
            })
        out.append({
            "id": raw["relic_id"],
            "name": r["name"],
            "color": r["color"][0],
            "kind": r["kind"],
            "effects": effects,
            "nightfarer": r["nightfarer"],
            "unverified": [f.split(":", 1)[1] for f in r["flags"] if f.startswith("unverified_effect:")],
            "notes": raw.get("notes", ""),
        })
    return out


# ---------------------------------------------------------------- vessels

def load_vessels(nightfarer):
    """Vessels for one Nightfarer, plus the four grails (reference/vessels.json)."""
    return [{"name": n, "normal": a, "deep": b}
            for n, (a, b) in scoring_vessels.load_vessels(nightfarer).items()]


# ---------------------------------------------------------------- build files
#
# Build files are written by the scoring scripts (scripts/buildfile.py) into
# builds/<name>.json; builds saved from the workshop use the same format in
# builds/saved/<name>.json. They hold relic ids only.

SLUG_RE = re.compile(r"[^a-z0-9]+")
STEM_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
ID_RE = re.compile(r"R\d{5}")


def slugify(name):
    return SLUG_RE.sub("-", name.lower()).strip("-")


def _safe_stem(stem):
    return bool(STEM_RE.fullmatch(stem))


def _read_builds(folder, source):
    from .scoring_api import loadout_scorer

    out = []
    for path in sorted(folder.glob("*.json")):
        b = json.loads(path.read_text())
        b["id"] = f"{source}:{path.stem}"
        b["source"] = source
        for i, lo in enumerate(b.get("loadouts", [])):
            lo["id"] = f"{b['id']}#{i}"
            lo["scorer"] = lo.get("scorer") or loadout_scorer(b, lo)
        out.append(b)
    return out


def list_builds():
    """Script-generated builds, then saved ones."""
    return _read_builds(BUILDS, "script") + (_read_builds(SAVED, "saved") if SAVED.exists() else [])


def read_md(stem):
    path = BUILDS / f"{stem}.md"
    if not _safe_stem(stem) or not path.exists():
        return None
    return path.read_text()


def validate_loadout(lo):
    """Error message for a loadout to be saved, or None."""
    if not isinstance(lo, dict):
        return "loadout must be an object"
    for side in ("normal", "deep"):
        colors = lo.get(side + "_colors")
        if not isinstance(colors, str) or len(colors) != 3 or not set(colors) <= COLORS:
            return f"{side}_colors must be three of RGBYW"
        ids = lo.get(side)
        if not isinstance(ids, list) or len(ids) != 3:
            return f"{side} must list three relic ids (null for empty)"
        if not all(i is None or (isinstance(i, str) and ID_RE.fullmatch(i)) for i in ids):
            return f"{side} has a bad relic id"
    if lo.get("vessel") is not None and not isinstance(lo["vessel"], str):
        return "vessel must be a string"
    return None


def save_build(req, overwrite=False):
    """Save {name, nightfarer, notes?, based_on?, loadout} as builds/saved/<slug>.json.

    Returns (build id, error).
    """
    name = req.get("name")
    if not isinstance(name, str) or not slugify(name):
        return None, "name is required"
    if req.get("nightfarer") not in NIGHTFARERS:
        return None, "nightfarer must be one of " + ", ".join(NIGHTFARERS)
    lo = req.get("loadout")
    err = validate_loadout(lo)
    if err:
        return None, err
    scorer = req.get("scorer")
    if scorer is not None and not (isinstance(scorer, dict) and isinstance(scorer.get("config"), str)
                                   and isinstance(scorer.get("params", {}), dict)):
        return None, "scorer must be {config, params}"
    slug = slugify(name)
    path = SAVED / f"{slug}.json"
    if path.exists() and not overwrite:
        return None, f"a saved build named {slug!r} already exists"
    build = {
        "format": 1,
        "name": name,
        "nightfarer": req["nightfarer"],
        "writeup": None,
        "based_on": req.get("based_on"),
        "scorer": scorer,  # how to score this build (copied from the loadout it came from)
        "notes": req.get("notes") or "",
        "loadouts": [{
            "variant": None,
            "vessel": lo.get("vessel"),
            "normal_colors": lo["normal_colors"],
            "deep_colors": lo["deep_colors"],
            "normal": lo["normal"],
            "deep": lo["deep"],
            "score": None,
        }],
    }
    SAVED.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(build, indent=2) + "\n")
    return f"saved:{slug}", None


def delete_saved(slug):
    path = SAVED / f"{slug}.json"
    if not _safe_stem(slug) or not path.exists():
        return False
    path.unlink()
    return True
