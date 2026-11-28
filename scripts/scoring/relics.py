"""Relics parsed from the DB, independent of any build."""
import json
from pathlib import Path

from .model import DORMANT_RE, START_RE, family

DB = Path(__file__).resolve().parents[2] / "mfk-relicdb.json"


class Relic:
    """One active relic. Build-dependent values (solo score, ...) live on the Build."""

    __slots__ = ("id", "name", "color", "kind", "effects", "parsed", "dormant", "curses", "unverified", "start")

    def __init__(self, raw):
        r = raw["relic"]
        self.id = raw["relic_id"]
        self.name = r["name"]
        self.color = r["color"][0]
        self.kind = r["kind"]
        self.effects = r["effects"]
        self.unverified = [f.split(":", 1)[1] for f in r["flags"] if f.startswith("unverified_effect:")]
        self.parsed = []  # (family, tier, text) for every non-Dormant effect
        self.dormant = []
        self.curses = []
        self.start = []  # starting-armament affinities: "poison", "holy", ...
        for e in self.effects:
            m = DORMANT_RE.match(e["text"])
            if m:
                self.dormant.append(m.group(1))
            else:
                fam, tier = family(e["text"])
                self.parsed.append((fam, tier, e["text"]))
                s = START_RE.match(e["text"])
                if s:
                    self.start.append((s.group(1) or s.group(2)).lower())
            if e["curse"]:
                self.curses.append(e["curse"])

    def fits(self, slot):
        return slot == "W" or slot == self.color

    def has(self, fam):
        return any(f == fam for f, _, _ in self.parsed)

    def __repr__(self):
        return f"<Relic {self.id} {self.name}>"


_cache = {}


def load_relics(db=DB):
    """Active relics, parsed once per DB modification time."""
    db = Path(db)
    mtime = db.stat().st_mtime
    hit = _cache.get(db)
    if hit and hit[0] == mtime:
        return hit[1]
    data = json.loads(db.read_text())
    relics = [Relic(r) for r in data["relics"] if r["status"] == "active"]
    _cache[db] = (mtime, relics)
    return relics
