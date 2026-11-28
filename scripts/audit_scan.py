# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["opencv-python-headless", "numpy", "pytesseract", "rapidfuzz"]
# ///
"""Look for misreads in a scan_relics.py result that nothing flagged.

Re-reads every relic's panel crop (from scan_relics.py --debug-dir) with a different OCR
preparation and compares the clean result with the DB. Two independent readings that
agree are very unlikely to share a misread, so only these need a look:

  - DISAGREE: the second reading is clean but different. One of the two is wrong.
  - UNCONFIRMED: the second reading has flags, so it confirms nothing.

Each is listed with its crop so it can be checked by eye. In practice the second reading
is the wrong one in most disagreements: it drops "+1" tiers, misses lines and confuses
HP/FP more often. A disagreement is still worth a look; this audit caught a dropped line.

Usage:
  uv run scripts/scan_relics.py VIDEO -o new.json --debug-dir crops/
  uv run scripts/audit_scan.py new.json crops/ --video VIDEO [--prev mfk-relicdb.json]
"""

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan_relics as sr  # noqa: E402

AUDIT_VARIANT = 1  # a PREP_VARIANT the scan does not use first


def _read(args):
    path, shape = args
    crop = cv2.imread(str(path))
    h, w = shape
    frame = np.zeros((h, w, 3), np.uint8)
    x0, y0, _, _ = sr.scaled(sr.PANEL, w, h)
    frame[y0 : y0 + crop.shape[0], x0 : x0 + crop.shape[1]] = crop
    return path, sr.read_panel(frame, AUDIT_VARIANT)


def content(x):
    return x["name"], [(e["text"], e["curse"]) for e in x["effects"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("db", type=Path)
    ap.add_argument("crops", type=Path, help="scan_relics.py --debug-dir output")
    ap.add_argument("--video", type=Path, required=True, help="the scanned video (for its frame size)")
    ap.add_argument("--prev", type=Path, default=Path("mfk-relicdb.json"))
    ap.add_argument("--fixed", type=Path, default=Path(__file__).resolve().parent.parent
                    / "reference" / "fixed-relics.json")
    args = ap.parse_args()

    cap = cv2.VideoCapture(str(args.video))
    shape = (int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)), int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)))
    cap.release()
    vocab = sr.Vocab.from_db(json.loads(args.prev.read_text()) if args.prev.exists() else {})
    if args.fixed.exists():
        vocab.add_fixed(json.loads(args.fixed.read_text())["relics"])
    relics = json.loads(args.db.read_text())["relics"]

    agree, unconfirmed, disagree = 0, [], []
    crops = sorted(args.crops.glob("*.png"))
    with ProcessPoolExecutor() as ex:
        for path, raw in ex.map(_read, ((p, shape) for p in crops), chunksize=8):
            t = float(path.stem.split("_")[1])
            row = min(relics, key=lambda r: abs(r["relic"]["start_s"] - t))
            if abs(row["relic"]["start_s"] - t) > 0.02 or not raw.lines:
                continue  # an empty grid cell
            x = sr.build_relic(raw, vocab)
            if x["flags"]:
                unconfirmed.append((row, path, None))
            elif content(x) == content(row["relic"]):
                agree += 1
            else:
                disagree.append((row, path, x))

    def show(x):
        return f"{x['name']} :: " + " ; ".join(
            t + (f" <{c}>" if c else "") for t, c in content(x)[1])

    print(f"{len(relics)} relics: {agree} confirmed by a second reading, "
          f"{len(disagree)} DISAGREE, {len(unconfirmed)} UNCONFIRMED")
    for row, path, x in disagree:
        print(f"DISAGREE {row['relic_id']} {path}\n    db:     {show(row['relic'])}\n    second: {show(x)}")
    for row, path, _ in unconfirmed:
        print(f"UNCONFIRMED {row['relic_id']} {path}\n    db:     {show(row['relic'])}")


if __name__ == "__main__":
    main()
