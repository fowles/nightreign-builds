"""Compare two directories of build files: did any search result change?

Usage: uv run scripts/compare_builds.py OLD_DIR NEW_DIR [NAME ...]

For each (build, variant, vessel) top loadout: "same" (same relics), "tie"
(different relics, total within 0.01) or "CHANGED" (total moved). Exits 1 if
anything CHANGED or went missing.
"""
import argparse
import json
import sys
from pathlib import Path


def tops(path):
    b = json.loads(path.read_text())
    out = {}
    for lo in b["loadouts"]:
        if lo.get("rank", 1) == 1:
            out[(lo["variant"], lo["vessel"])] = lo
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old", type=Path)
    ap.add_argument("new", type=Path)
    ap.add_argument("names", nargs="*")
    args = ap.parse_args()
    names = args.names or sorted(p.stem for p in args.new.glob("*.json"))
    bad = 0
    counts = {"same": 0, "tie": 0}
    for name in names:
        old_p, new_p = args.old / f"{name}.json", args.new / f"{name}.json"
        if not old_p.exists() or not new_p.exists():
            print(f"MISSING {name}: {'old' if not old_p.exists() else 'new'}")
            bad += 1
            continue
        old, new = tops(old_p), tops(new_p)
        for key in sorted(set(old) | set(new), key=lambda k: (str(k[0]), k[1])):
            label = f"{name} [{key[0]}] {key[1]}"
            if key not in old or key not in new:
                print(f"MISSING {label}: only in {'new' if key in new else 'old'}")
                bad += 1
                continue
            a, b = old[key], new[key]
            ta, tb = a["score"]["total"], b["score"]["total"]
            if sorted(a["normal"] + a["deep"], key=str) == sorted(b["normal"] + b["deep"], key=str):
                counts["same"] += 1
            elif abs(ta - tb) <= 0.01:
                counts["tie"] += 1
                print(f"tie {label}: {ta} (relics differ: {a['normal'] + a['deep']} -> {b['normal'] + b['deep']})")
            else:
                bad += 1
                print(f"CHANGED {label}: {ta} -> {tb}")
    print(f"{counts['same']} same, {counts['tie']} ties, {bad} changed or missing")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
