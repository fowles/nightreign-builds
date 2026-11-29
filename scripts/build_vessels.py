"""Build reference/vessels.json: every vessel's slot colors, from the game's own tables.

The colors come from Data/chalicedata.json in ParaphrazeTutorials/nightreign-data-tools,
at the commit build_lexicon.py pins (a SmithBox export of the game files). It has the
seven vessels of each Nightfarer, in a fixed order by id (<n>000..<n>006), but some of
its names are missing or copied from another Nightfarer, so names are built here from
that order. The four grails every Nightfarer can use are not in the export; their
colors are one per grail by definition (eldenring.wiki.gg, Fextralife).

Usage:
  uv run scripts/build_vessels.py           # (re)write reference/vessels.json
  uv run scripts/build_vessels.py --check   # exit 1 if the committed file is stale
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from build_lexicon import COMMIT, GAME_FILES_DATE, REPO, fetch

ROOT = Path(__file__).resolve().parent.parent
CHALICES = "Data/chalicedata.json"
SLOTS = ("1", "2", "3")
COLORS = {"Red": "R", "Blue": "B", "Yellow": "Y", "Green": "G", "White": "W"}
# Name pattern by position in a Nightfarer's id block; {0} is the possessive.
PATTERNS = ("{0} Urn", "{0} Goblet", "{0} Chalice", "Soot-Covered {0} Urn",
            "Sealed {0} Urn", "Decrepit {0} Goblet", "Forgotten {0} Goblet")
GRAILS = (("Sacred Erdtree Grail", "YYY"), ("Spirit Shelter Grail", "GGG"),
          ("Giant's Cradle Grail", "BBB"), ("Scadutree Grail", "RRR"))


def possessive(nightfarer: str) -> str:
    return nightfarer + ("'" if nightfarer.endswith("s") else "'s")


def colors(row: dict, side: str) -> str:
    return "".join(COLORS[row[f"{side}{i}"]] for i in SLOTS)


def build(chalices: list[dict], source: dict) -> dict:
    """The vessels dict. Raises ValueError on a row that doesn't fit the expected layout."""
    vessels = []
    for row in sorted(chalices, key=lambda r: int(r["chaliceID"])):
        cid = int(row["chaliceID"])
        index = cid % 1000
        if index >= len(PATTERNS):
            raise ValueError(f"chalice {cid} is past the seven vessels a Nightfarer has")
        try:
            normal, deep = colors(row, "standard"), colors(row, "depth")
        except KeyError as e:
            raise ValueError(f"chalice {cid} has an unknown slot color {e}") from None
        vessels.append({"name": PATTERNS[index].format(possessive(row["character"])),
                        "nightfarer": row["character"], "chalice_id": cid,
                        "normal": normal, "deep": deep, "source": "game"})
    for name, c in GRAILS:
        vessels.append({"name": name, "nightfarer": None, "chalice_id": None,
                        "normal": c, "deep": c, "source": "wiki"})
    names = [v["name"] for v in vessels]
    if len(set(names)) != len(names):
        raise ValueError("duplicate vessel names")
    return {"version": 1, "source": source, "vessels": vessels}


def render(vessels: dict) -> str:
    return json.dumps(vessels, indent=1, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "reference" / "vessels.json")
    ap.add_argument("--check", action="store_true", help="exit 1 if --out is not up to date")
    args = ap.parse_args(argv)

    vessels = build(json.loads(fetch(CHALICES)),
                    {"repo": f"https://github.com/{REPO}", "commit": COMMIT,
                     "path": CHALICES, "game_files_date": GAME_FILES_DATE})
    text = render(vessels)
    if args.check:
        if not args.out.exists() or args.out.read_text() != text:
            print(f"{args.out} is stale: run uv run scripts/build_vessels.py", file=sys.stderr)
            return 1
        return 0
    args.out.write_text(text)
    print(f"{args.out}: {len(vessels['vessels'])} vessels", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
