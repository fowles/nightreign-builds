"""Check a relic DB against the reference list of fixed-effect relics.

reference/fixed-relics.json lists every relic whose effects never vary: remembrance and
Nightlord relics (unique names), and Small Jar Bazaar / Collector Signboard relics (generic
"Grand Burning Scene"-style names with fixed effects). They make a ground truth for scans:

  - FAIL: a relic with a unique fixed name whose color, kind or effects differ from the
    reference (a misread, or a wrong reference entry).
  - WARN: a non-generic name the reference does not know (a misread name, or a gap in the
    reference).
  - NEAR: a generic-named relic matching a Bazaar/Collector relic in all but one effect.
    Usually a random relic that shares two effects, but check it: it can be a misread, or
    an error in the reference.
  - INFO: the Bazaar/Collector relics found, matched exactly.

Usage: python -I scripts/check_fixed_relics.py [DB ...] [--ref reference/fixed-relics.json]
Exits 1 if anything FAILs.
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GENERIC = re.compile(r"^(Deep )?(Delicate|Polished|Grand) (Burning|Drizzly|Luminous|Tranquil) Scene$")


def effects_str(effects):
    return " ; ".join(e["text"] + (f" <{e['curse']}>" if e["curse"] else "") for e in effects)


def signature(x):
    """Color, kind and effects; effect order is ignored because the reference takes it from
    the wiki, which lists some relics' effects in a different order than the game shows."""
    effects = sorted((e["text"], e["curse"] or "") for e in x["effects"])
    return (x["color"], x["kind"], tuple(effects))


def check(db_path, ref):
    relics = json.loads(Path(db_path).read_text())["relics"]
    unique = defaultdict(list)  # name -> reference variants
    generic = defaultdict(list)  # name -> reference relics
    for r in ref:
        (generic if GENERIC.match(r["name"]) else unique)[r["name"]].append(r)

    fails, warns, near, found = [], [], [], []
    for row in relics:
        x, rid = row["relic"], row["relic_id"]
        if row.get("status", "active") != "active":
            continue
        name = x["name"]
        if name in unique:
            if signature(x) not in {signature(v) for v in unique[name]}:
                want = unique[name][0]
                fails.append(f"{rid} {name}: got [{x['color']} {x['kind']}] {effects_str(x['effects'])}"
                             f"\n      want [{want['color']} {want['kind']}] {effects_str(want['effects'])}")
        elif not GENERIC.match(name):
            warns.append(f"{rid} {name}: unique name not in the reference "
                         f"[{x['color']} {x['kind']}] {effects_str(x['effects'])}")
        else:
            for want in generic.get(name, []):
                if signature(x) == signature(want):
                    found.append(f"{rid} {name} ({want['category']}): {effects_str(x['effects'])}")
                    break
                have = {(e["text"], e["curse"]) for e in x["effects"]}
                same = sum((e["text"], e["curse"]) in have for e in want["effects"])
                if (x["color"], x["kind"]) == (want["color"], want["kind"]) \
                        and len(x["effects"]) == len(want["effects"]) \
                        and same == len(want["effects"]) - 1 and same >= 2:
                    near.append(f"{rid} {name}: all but one effect match a {want['category']} relic"
                                 f"\n      got  {effects_str(x['effects'])}"
                                 f"\n      want {effects_str(want['effects'])}")
    return fails, warns, near, found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dbs", nargs="*", default=[str(ROOT / "mfk-relicdb.json")])
    ap.add_argument("--ref", default=str(ROOT / "reference" / "fixed-relics.json"))
    args = ap.parse_args()
    ref = json.loads(Path(args.ref).read_text())["relics"]

    failed = False
    for db in args.dbs:
        fails, warns, near, found = check(db, ref)
        print(f"== {db}: {len(fails)} FAIL, {len(warns)} WARN, {len(near)} NEAR, "
              f"{len(found)} Bazaar/Collector relics found")
        for line in fails:
            print("FAIL", line)
        for line in warns:
            print("WARN", line)
        for line in near:
            print("NEAR", line)
        for line in found:
            print("INFO", line)
        failed |= bool(fails)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
