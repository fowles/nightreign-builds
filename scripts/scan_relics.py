# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["opencv-python-headless", "numpy", "tesserocr", "rapidfuzz"]
# ///
"""Build a relic DB from a screen recording of the Relic Rites "All Relics" grid.

The recording steps the grid cursor through every relic; the detail panel under the grid
shows the selected relic's name and effects (each curse in blue under its effect). This:

  1. decodes the video, tracking the grid cursor (each step right = one relic, even when
     two identical relics sit side by side) and the detail panel (stable runs of frames),
  2. OCRs the sharpest frame of each relic with tesseract, one text row at a time: curses
     are told apart by their blue text, wrapped lines by the missing slot icon,
  3. snaps each text to a vocabulary of names / effects / curses. The vocabulary is the
     previous DB's texts, plus texts this scan reads identically on 3+ relics, plus texts
     the previous DB had as unverified once this scan reads them the same way. Text that
     matches nothing closely is kept as read and flagged (`unverified_effect:<text>`,
     `unverified_curse:`, `unverified_name:`, `unverified_color:`),
  4. writes a fresh DB in the mfk-relicdb.json schema, reusing the previous DB's relic_ids
     for relics with the same content (then near-same content, then same name at the same
     moment of the same recording); other relics get new ids from the previous DB's
     `next_relic_id`, a high-water mark that never goes down, so the id of a relic that
     was sold and deleted from the DB is never handed to another relic.

Layout coordinates are for a 1280x714 recording; other sizes are scaled proportionally.
Run with --debug-dir to see the panel crop read for every relic.

Usage:
  uv run scripts/scan_relics.py mfk-relic.mp4 -o new-relicdb.json \
      [--prev mfk-relicdb.json] [--min-effects N] [--debug-dir DIR] [--source URL]
"""

from __future__ import annotations

import argparse
import datetime as dt
import functools
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from collections.abc import Iterator
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
import tesserocr
from rapidfuzz import fuzz, process
from rapidfuzz.distance import Levenshtein

# --- layout, in 1280x714 reference pixels: (x0, y0, x1, y1) ---------------------------
REF_W, REF_H = 1280, 714
PANEL = (712, 508, 1235, 662)  # name + effect lines
NAME = (712, 508, 1235, 534)
BODY = (739, 534, 1235, 662)  # starts right of the slot icons
ICON = (620, 495, 705, 588)  # big relic icon (color fallback)
SLOT_ICON_X = (717, 739)  # small per-effect icon left of each effect line
HP_FP_ICON_SPLIT = -14  # slot icon R - B: above is an HP (red) icon, below an FP (blue) one
LINE_MAX_H = 22  # one text line's ink is ~13-16 px tall; lines are ~19.5 px apart
WORD_GAP = 14  # wider blank columns than this end a line's text (word spaces are ~4-6 px)
JUNK_CONF = 60  # low-confidence specks at a line's ends below this are dropped (see ocr_line)

CHANGE_THRESHOLD = 0.5  # mean abs diff (0-255) of downscaled panel between frames

SNAP_OK = 92  # confidence (fuzz.ratio) recorded for a text snapped to the vocabulary
SNAP_MAX_EDITS = 4  # more edits than this (or 1 per 6 chars) is a different text
SAME_MOMENT_S = 0.3  # max start-time gap for matching a misread relic to the previous DB
RETRY_CONF = 85  # read a relic's other frames too if any line's confidence is below this

COLOR_WORDS = {"Burning": "Red", "Drizzly": "Blue", "Luminous": "Yellow", "Tranquil": "Green"}
SIZE_WORDS = ("Delicate", "Polished", "Grand")
# every generic relic name; unique (remembrance/boss) names come from the previous DB
GENERIC_NAMES = {
    f"{deep}{size} {word} Scene"
    for deep in ("", "Deep ") for size in SIZE_WORDS for word in COLOR_WORDS
}
TIER_RE = re.compile(r"\s*\+\s*(\d)\s*$")
TAG_RE = re.compile(r"^\[([A-Za-z]+)\]")


def scaled(box, w, h):
    sx, sy = w / REF_W, h / REF_H
    x0, y0, x1, y1 = box
    return int(x0 * sx), int(y0 * sy), int(x1 * sx), int(y1 * sy)


def crop(img, box):
    h, w = img.shape[:2]
    x0, y0, x1, y1 = scaled(box, w, h)
    return img[y0:y1, x0:x1]


# --- 1. segmentation ------------------------------------------------------------------
# The grid cursor is the source of truth for "next relic": each step right (or onto the
# next row) is a new relic, even when two identical relics sit side by side and the
# detail panel does not change. When the cursor steps past the last column the grid
# scrolls: the cursor shows in the next row for a frame or two, then jumps back a row
# (-8 cells) onto the same relic.
GRID_COLS, GRID_ROWS = 8, 5
GRID_X0, GRID_Y0, GRID_DX, GRID_DY = 649, 168, 73, 70  # cell centers
CURSOR_HALF = 31  # half the cell frame size
CURSOR_MIN_CONTRAST = 12  # highlighted frame vs median cell frame brightness (~25-40 seen)
KEEP = (610, 488, 1240, 666)  # stored per candidate frame: big icon + detail panel
SAME_PANEL_DIFF = 1.8  # max panel signature difference for another run's frame to be read
MAX_ALTERNATES = 3
RUN_FRAMES = 4  # frames kept from a relic's main run; all but the first read only on doubt


@dataclass
class Segment:
    """One relic: its frame span and the best frames to read it from (best first)."""

    start_f: int
    end_f: int  # inclusive
    frames: list  # KEEP-sized crops from the longest stable panel run, sharpest first
    # frames of other stable runs showing the same panel, sharpest first: read only when
    # the main frames are unclear (the video can sit blurred, then sharpen in place)
    alternates: list = field(default_factory=list)


@functools.cache
def cursor_boxes(h, w):
    """Corner indices of each cell's cursor-frame ring for a frame of this size: the grid's
    bounding box (y0, y1, x0, x1), then outer and inner box corners relative to it, as
    (rows, cols) index arrays into its integral image, and each ring's area."""
    sx, sy = w / REF_W, h / REF_H
    o0, o1 = (CURSOR_HALF + 2) * sx, (CURSOR_HALF + 3) * sx
    i0, i1 = (CURSOR_HALF - 3) * sx, (CURSOR_HALF - 2) * sx
    outer, inner, area = [], [], []
    for r in range(GRID_ROWS):
        for c in range(GRID_COLS):
            cx, cy = (GRID_X0 + c * GRID_DX) * sx, (GRID_Y0 + r * GRID_DY) * sy
            outer.append((int(cx - o0), int(cy - o0), int(cx + o1), int(cy + o1)))
            inner.append((int(cx - i0), int(cy - i0), int(cx + i1), int(cy + i1)))
            area.append((int(cx + o1) - int(cx - o0)) ** 2 - (int(cx + i1) - int(cx - i0)) ** 2)
    outer, inner = np.array(outer), np.array(inner)
    x0, y0 = outer[:, 0].min(), outer[:, 1].min()
    x1, y1 = outer[:, 2].max() + 1, outer[:, 3].max() + 1
    # box sum = ii[y1, x1] - ii[y0, x1] - ii[y1, x0] + ii[y0, x0], in grid-crop coordinates
    def corners(b):
        bx0, by0, bx1, by1 = (b - [x0, y0, x0, y0]).T
        return np.stack([by1, by0, by1, by0]), np.stack([bx1, bx1, bx0, bx0])
    return (y0, y1, x0, x1), corners(outer), corners(inner), np.maximum(np.array(area), 1)


_SIGNS = np.array([1, -1, -1, 1])[:, None]


def cursor_cell(gray) -> int:
    """Index (row * GRID_COLS + col) of the highlighted grid cell, or -1."""
    (y0, y1, x0, x1), outer, inner, area = cursor_boxes(*gray.shape)
    ii = cv2.integral(gray[y0:y1, x0:x1]).astype(np.int64)
    vals = ((_SIGNS * ii[outer]).sum(0) - (_SIGNS * ii[inner]).sum(0)) / area
    k = int(vals.argmax())
    return k if vals[k] - np.median(vals) > CURSOR_MIN_CONTRAST else -1


def sharpness(gray) -> float:
    """Variance of the Laplacian over the detail panel: drops while the panel cross-fades
    or the video's compression blurs it (~1190 blurred vs ~1360 sharp on one relic)."""
    return float(cv2.Laplacian(crop(gray, PANEL), cv2.CV_64F).var())


def advanced(prev_cell: int, cell: int) -> bool:
    """Did the cursor move on to another relic? Backward jumps are grid scrolls (+1 row)."""
    d = cell - prev_cell
    return (d if d >= 0 else d + GRID_COLS) > 0


def open_video(path: Path):
    """-> (capture, fps, frame shape (h, w))"""
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        sys.exit(f"cannot open {path}")
    shape = (int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)), int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)))
    return cap, cap.get(cv2.CAP_PROP_FPS) or 30.0, shape


def segment_video(cap) -> Iterator[Segment]:
    """Decode the video, yielding each relic's Segment as soon as the cursor leaves it."""
    relic_start = 0
    runs = []  # stable panel runs in the current relic: [length, [(sharpness, crop, sig)]]
    prev_sig, last_cell, i = None, -1, 0

    def close_relic(end_i):
        if not runs:
            return None
        # Read the longest stable run. Other runs are fades, flicker, or the next relic's
        # panel appearing just before the cursor is seen to move, so the retry frame comes
        # from the same run.
        best = max(runs, key=lambda r: r[0])
        # sharpest first: a slow cross-fade can stay under CHANGE_THRESHOLD per frame
        # then frames spread over the run: sharpness misjudges some compression blur
        kept = sorted(best[1], key=lambda fr: -fr[0])[:1]
        spread = np.linspace(0, len(best[1]) - 1, RUN_FRAMES + 1).round().astype(int)
        kept += [best[1][j] for j in dict.fromkeys(spread) if best[1][j] is not kept[0]]
        # Alternates: frames of other runs that show the same panel, e.g. the video sharpening
        # after a blurred stretch (a different relic's panel differs by 2.8+).
        main_sig = kept[0][2]
        others = sorted((fr for r in runs if r is not best for fr in r[1]
                         if float(np.abs(fr[2] - main_sig).mean()) < SAME_PANEL_DIFF),
                        key=lambda fr: -fr[0])
        return Segment(relic_start, end_i, [fr[1] for fr in kept[:RUN_FRAMES]],
                       [fr[1] for fr in others[:MAX_ALTERNATES]])

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cell = cursor_cell(gray)
        sig = cv2.resize(crop(gray, PANEL), (128, 36)).astype(np.float32)
        new_relic = cell >= 0 and last_cell >= 0 and advanced(last_cell, cell)
        if cell >= 0:
            last_cell = cell
        if new_relic:
            if sg := close_relic(i - 1):
                yield sg
            relic_start, runs = i, []
        if (new_relic or not runs or prev_sig is None
                or float(np.abs(sig - prev_sig).mean()) > CHANGE_THRESHOLD):
            runs.append([0, []])
        run = runs[-1]
        run[0] += 1
        run[1].append((sharpness(gray), crop(frame, KEEP).copy(), sig))
        if len(run[1]) > 16:  # a sample of the run is enough; bound memory
            run[1] = run[1][::2]
        prev_sig, i = sig, i + 1
    if sg := close_relic(i - 1):
        yield sg
    cap.release()


def uncrop(keep_img, shape):
    """Place a KEEP crop back on a blank full-size frame so layout boxes apply."""
    h, w = shape
    full = np.zeros((h, w, 3), np.uint8)
    x0, y0, x1, y1 = scaled(KEEP, w, h)
    full[y0:y1, x0:x1] = keep_img
    return full


# --- 2. OCR ---------------------------------------------------------------------------
@dataclass
class Line:
    text: str
    y: int
    blue: bool
    has_icon: bool
    conf: float = 100.0
    icon_bgr: tuple = (0.0, 0.0, 0.0)  # mean color of the slot icon (HP red, FP blue)


@dataclass
class RawRelic:
    name: str
    lines: list[Line]
    icon_bgr: tuple[float, float, float]
    name_conf: float = 0.0

    def min_conf(self):
        return min([self.name_conf, *(ln.conf for ln in self.lines)])


# Ways to prepare a line image for tesseract: (upscale, interpolation, unsharp amount).
# The first is used for every relic; the others only when a reading is still in doubt.
# Soft, compressed text (mfk-relic-v2.mp4) reads better larger and sharpened, and which
# one works differs from line to line.
PREP_VARIANTS = (
    (3, cv2.INTER_CUBIC, 0.0),
    (4, cv2.INTER_CUBIC, 1.0),
    (5, cv2.INTER_CUBIC, 1.0),
    (4, cv2.INTER_LANCZOS4, 1.0),
)
PREP_PAD = 8  # px of padding per unit of upscale


def prep(img_bgr, variant=0):
    """Light text on dark background -> dark text on light, upscaled and padded."""
    k, interp, sharpen = PREP_VARIANTS[variant]
    v = img_bgr.max(axis=2)
    v = cv2.resize(v, None, fx=k, fy=k, interpolation=interp)
    if sharpen:
        blur = cv2.GaussianBlur(v, (0, 0), k * 0.5)
        v = cv2.addWeighted(v, 1 + sharpen, blur, -sharpen, 0)
    v = 255 - cv2.normalize(v, None, 0, 255, cv2.NORM_MINMAX)
    # tesseract misreads glyphs touching the image edge; pad with the background level
    bg, pad = int(np.median(v)), PREP_PAD * k
    return cv2.copyMakeBorder(v, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=bg)


def text_rows(img_bgr, min_h=5, pad=3, max_h=None):
    """Horizontal bands holding text: [(y0, y1)] in crop px.

    Found from the row profile of bright pixels; this keeps tesseract from merging or
    splitting lines on its own, which it does on this layout now and then. A band taller
    than max_h is two lines whose descenders and ascenders touch (blurrier recordings);
    it is split at its faintest row.
    """
    v = img_bgr.max(axis=2)
    thr, _ = cv2.threshold(v, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    ink = (v > max(thr, np.median(v) + 30)).sum(axis=1)
    runs, y = [], 0
    while y < len(ink):
        if ink[y]:
            y0 = y
            while y < len(ink) and ink[y]:
                y += 1
            runs.append((y0, y))
        y += 1

    def split(y0, y1):
        if max_h is None or y1 - y0 <= max_h:
            return [(y0, y1)]
        margin = max((y1 - y0) // 4, 1)
        cut = y0 + margin + int(np.argmin(ink[y0 + margin : y1 - margin]))
        return split(y0, cut) + split(cut + 1, y1)

    rows = [r for y0, y1 in runs for r in split(y0, y1)]
    return [(max(y0 - pad, 0), min(y1 + pad, len(ink))) for y0, y1 in rows if y1 - y0 >= min_h]


def ink_span(img_bgr, max_gap):
    """Columns [x0, x1) of the text starting at the left: ink runs separated by less than
    max_gap px. Stray background speckle further right is left out."""
    v = img_bgr.max(axis=2)
    thr, _ = cv2.threshold(v, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    xs = np.flatnonzero((v > max(thr, np.median(v) + 30)).any(axis=0))
    if not len(xs):
        return None
    end = xs[0]
    for x in xs[1:]:
        if x - end > max_gap:
            break
        end = x
    return int(xs[0]), int(end) + 1


def tessdata_dir() -> str:
    """The tessdata folder: $TESSDATA_PREFIX, else the one the tesseract CLI reports
    (the tesserocr wheel bundles libtesseract but no language data)."""
    if os.environ.get("TESSDATA_PREFIX"):
        return os.environ["TESSDATA_PREFIX"]
    out = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True)
    m = re.search(r'"(.+?)"', out.stdout + out.stderr)
    if not m:
        sys.exit("cannot find tessdata: install tesseract or set TESSDATA_PREFIX")
    return m.group(1)


_TESS = None  # one engine per process: loading the model costs more than reading a line


def ocr_words(gray, psm):
    """Words tesseract reads in a grayscale image: {text, conf, left, width} lists, in the
    shape of pytesseract.image_to_data's word rows."""
    global _TESS
    if _TESS is None:
        _TESS = tesserocr.PyTessBaseAPI(path=tessdata_dir(), lang="eng")
    api = _TESS
    api.SetPageSegMode(psm)
    gray = np.ascontiguousarray(gray)
    api.SetImageBytes(gray.tobytes(), gray.shape[1], gray.shape[0], 1, gray.shape[1])
    api.Recognize()
    data = {"text": [], "conf": [], "left": [], "width": []}
    it, level = api.GetIterator(), tesserocr.RIL.WORD
    if it is not None and not it.Empty(level):
        while True:
            x0, _, x1, _ = it.BoundingBox(level)
            data["text"].append(it.GetUTF8Text(level) or "")
            data["conf"].append(it.Confidence(level))
            data["left"].append(x0)
            data["width"].append(x1 - x0)
            if not it.Next(level):
                break
    return data


def ocr_line(img_bgr, max_gap=None, margin=6, variant=0):
    """One text line -> (text, x0, x1, conf) in crop px, or None.

    With max_gap, OCR only the ink span (a short word alone in a wide strip often reads
    as nothing), retrying as a single word if the line reading finds none. Low-confidence
    junk at either end ("a@a", "PS" from background speckle) is dropped.
    """
    off = 0
    if max_gap is not None:
        span = ink_span(img_bgr, max_gap)
        if span is None:
            return None
        off = max(span[0] - margin, 0)
        img_bgr = img_bgr[:, off : span[1] + margin]
    for psm in (tesserocr.PSM.SINGLE_LINE, tesserocr.PSM.SINGLE_WORD):
        data = ocr_words(prep(img_bgr, variant), psm)
        ks = [k for k, w in enumerate(data["text"]) if w.strip()]
        if ks:
            break
    else:
        return None

    def unsure(k):
        return float(data["conf"][k]) < JUNK_CONF

    def no_letters(w):
        return not re.search(r"[A-Za-z]", w)

    # trailing: speckle read as "a@a", "PS", ";" (real line ends are words or "+N")
    while len(ks) > 1 and unsure(ks[-1]) and (
            no_letters(data["text"][ks[-1]]) and not re.fullmatch(r"\+\d", data["text"][ks[-1]])
            or len(data["text"][ks[-1]]) <= 3 and not data["text"][ks[-1]].isalpha()
            or len(data["text"][ks[-1]]) <= 2):
        ks.pop()
    # leading: only symbols; "[Recluse]" and the "is" of "is low" are real
    while len(ks) > 1 and unsure(ks[0]) and no_letters(data["text"][ks[0]]):
        ks.pop(0)
    scale = PREP_VARIANTS[variant][0]
    pad = PREP_PAD * scale
    x0 = off + max(min(data["left"][k] for k in ks) - pad, 0) // scale
    x1 = off + (max(data["left"][k] + data["width"][k] for k in ks) - pad) // scale
    text = " ".join(data["text"][k] for k in ks)
    conf = float(np.mean([float(data["conf"][k]) for k in ks]))
    return text, x0, x1, conf


def is_blue(patch_bgr) -> bool:
    """Curse lines are pale blue; effect lines are off-white.

    Measured on the brightest 3% of pixels (glyph cores, free of background bleed):
    (B - R) / B is 0.09-0.14 for effect text and 0.18-0.23 for curse text.
    """
    px = patch_bgr.reshape(-1, 3).astype(np.float32)
    if len(px) == 0:
        return False
    lum = px.max(axis=1)
    b, g, r = px[lum >= np.percentile(lum, 97)].mean(axis=0)
    return b > 0 and (b - r) / b > 0.16


def read_panel(frame, variant=0) -> RawRelic:
    h, w = frame.shape[:2]
    got = ocr_line(crop(frame, NAME), variant=variant)
    name, name_conf = (got[0], got[3]) if got else ("", 0.0)

    body = crop(frame, BODY)
    bx0, by0, _, _ = scaled(BODY, w, h)
    ix0, _, ix1, _ = scaled((SLOT_ICON_X[0], 0, SLOT_ICON_X[1], 0), w, h)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    lines = []
    line_max = round(LINE_MAX_H * h / REF_H)
    word_gap = round(WORD_GAP * w / REF_W)
    for y0, y1 in text_rows(body, max_h=line_max):
        got = ocr_line(body[y0:y1], max_gap=word_gap, variant=variant)
        if not got:
            continue
        text, x0, x1, conf = got
        if x0 > 30 or len(re.findall(r"[A-Za-z]", text)) < 2:
            continue  # empty slot "-", or background noise (real lines start at the left)
        ay0, ay1 = by0 + y0, by0 + y1
        cy = (ay0 + ay1) // 2
        icon_patch = gray[max(cy - 6, 0) : cy + 6, ix0:ix1]
        # an icon row has std ~10-40; plain panel background next to wrapped/curse lines ~1
        has_icon = icon_patch.size > 0 and float(icon_patch.std()) > 6
        icon_px = frame[max(cy - 6, 0) : cy + 6, ix0:ix1].reshape(-1, 3).astype(np.float32)
        icon_bgr = tuple(float(c) for c in icon_px.mean(axis=0)) if len(icon_px) else (0, 0, 0)
        lines.append(Line(text, ay0, is_blue(body[y0:y1, x0:x1]), has_icon, conf, icon_bgr))
    icon = crop(frame, ICON)
    hsv = cv2.cvtColor(icon, cv2.COLOR_BGR2HSV)
    mask = (hsv[..., 1] > 90) & (hsv[..., 2] > 90)
    icon_bgr = tuple(float(c) for c in (icon[mask].mean(axis=0) if mask.any() else (0, 0, 0)))
    return RawRelic(name, lines, icon_bgr, name_conf)


# --- 3. vocabulary snapping -----------------------------------------------------------
def close_enough(raw, text, words=frozenset()):
    """Is the vocabulary text a plausible misread-fix of the OCR text?

    OCR errors are scattered letters ("Accack", "Faich", "Reiiced"); a different effect
    differs in a whole word ("Spears"/"Axes", "Magma Shot"/"Night Shard"). So: few edits
    overall, and no single word changed by more than one letter (two for words of 5+
    letters, three for 9+: "Conuntous", "'tncelligence"). Weapon classes differ by more:
    Spears/Axes, Bows/Claws, Halberds/Hammers.
    When OCR merged or split words ("arstart" for "at start"), compare with spaces removed.

    A word OCR read as a real word (one of `words`, the vocabulary's words) is never
    changed, except in case or punctuation ("inflicts"/"Inflicts", "allies"/"allies'"):
    misreads make non-words, while "HP"/"FP", "Fire"/"Fist" or "+1"/"+2" are
    different effects. Otherwise a correct "HP Restoration upon Claw Attacks" would be
    "fixed" into the vocabulary's "FP Restoration upon Claw Attacks".
    """
    if raw == text:
        return True
    if re.findall(r"\d", raw) != re.findall(r"\d", text):
        return False  # a tier or count ("+2", "3+") is never guessed
    if Levenshtein.distance(raw, text) > max(SNAP_MAX_EDITS, len(text) // 6):
        return False
    rw, tw = raw.split(), text.split()
    if len(rw) != len(tw):
        return Levenshtein.distance(raw.replace(" ", ""), text.replace(" ", "")) <= 2
    def bare(w):
        return re.sub(r"[^\w+]", "", w).lower()

    if any(bare(a) != bare(b) and a in words for a, b in zip(rw, tw)):
        return False
    dists = [Levenshtein.distance(a, b) for a, b in zip(rw, tw)]
    if all(d <= (3 if len(b) >= 9 else 2 if len(b) >= 5 else 1) for d, b in zip(dists, tw)):
        return True
    # one short word two letters off ("14P"/"HP", "tipon"/"upon") in an otherwise exact line
    # of 4+ words; weapon classes and damage types differ by 3+ (Bow/Axe, Fire/Holy)
    return len(tw) >= 4 and sorted(dists)[-2:] == [0, 2]


def tier(text):
    m = TIER_RE.search(text)
    return int(m.group(1)) if m else None


class Vocab:
    def __init__(self, names, effects, curses, unconfirmed=(), name_attrs=None):
        self.names = sorted(names)
        # (color, kind) of each unique relic name; their icons show no gem color
        self.name_attrs = name_attrs or {}
        self.effects = sorted(effects)
        self.curses = sorted(curses)
        # effect texts the previous scan was unsure of; trusted once this scan agrees
        self.unconfirmed = sorted(set(unconfirmed) - set(effects))

    def add_fixed(self, fixed):
        """Add the fixed-relic reference: its texts are known-good vocabulary, and its color
        and kind win for unique names (a previous DB may lack a relic, or have it wrong)."""
        self.names = sorted({*self.names, *(r["name"] for r in fixed)})
        texts = {e["text"] for r in fixed for e in r["effects"]}
        self.effects = sorted({*self.effects, *texts})
        self.unconfirmed = sorted(set(self.unconfirmed) - texts)
        for r in fixed:
            if r["name"] not in GENERIC_NAMES:
                self.name_attrs[r["name"]] = (r["color"], r["kind"])

    @classmethod
    def from_db(cls, db):
        names, effects, curses = set(), set(), set()
        flagged = set()
        for r in db.get("relics", []):
            x = r["relic"]
            names.add(x["name"])
            for f in x.get("flags", []):
                if f.startswith("unverified_effect:"):
                    flagged.add(f.split(":", 1)[1])
            for e in x["effects"]:
                effects.add(e["text"])
                if e["curse"]:
                    curses.add(e["curse"])
        # an effect seen only under an unverified flag is not trusted as vocabulary
        trusted = {e for e in effects if e not in flagged}
        for r in db.get("relics", []):
            x = r["relic"]
            bad = {f.split(":", 1)[1] for f in x.get("flags", []) if ":" in f}
            trusted |= {e["text"] for e in x["effects"] if e["text"] not in bad}
        attrs = defaultdict(set)
        for r in db.get("relics", []):
            x = r["relic"]
            attrs[x["name"]].add((x["color"], x["kind"]))
        name_attrs = {n: next(iter(a)) for n, a in attrs.items() if len(a) == 1}
        return cls(names | GENERIC_NAMES, trusted, curses, effects - trusted, name_attrs)

    def words(self):
        """Every word of every vocabulary text (cached until the vocabulary grows)."""
        key = (len(self.names), len(self.effects), len(self.curses), len(self.unconfirmed))
        if getattr(self, "_words_key", None) != key:
            texts = (*self.names, *self.effects, *self.curses, *self.unconfirmed)
            self._words = frozenset(w for t in texts for w in t.split())
            self._words_key = key
        return self._words

    def knows(self, raw, choices):
        """Does raw match a vocabulary entry closely enough to be snapped to it?"""
        text, _ = self.snap(raw, choices)
        return close_enough(raw, text, self.words())

    def fits_pattern(self, raw, choices):
        """Is raw an unseen text built like a known one? Only vocabulary words, and some
        known text has the same opening and closing words around a short differing middle:
        "HP Restoration upon Curved Sword Attacks" from "HP Restoration upon Bow Attacks",
        "... with 3+ Great Spears Equipped" from "... with 3+ Spears Equipped"."""
        rw = raw.split()
        if len(rw) < 3 or not all(w in self.words() for w in rw):
            return False
        for t in choices:
            tw = t.split()
            p = 0
            while p < min(len(rw), len(tw)) and rw[p] == tw[p]:
                p += 1
            q = 0
            while q < min(len(rw), len(tw)) - p and rw[-1 - q] == tw[-1 - q]:
                q += 1
            if p >= 1 and q >= 1 and p + q >= 2 and len(rw) - p - q <= 3 and len(tw) - p - q <= 3:
                return True
        return False

    def accepts(self, raw, choices):
        """Known text, or an unseen text that fits a known pattern."""
        return self.knows(raw, choices) or self.fits_pattern(raw, choices)

    @staticmethod
    def snap(raw, choices):
        """-> (text, score). Prefers candidates whose `+N` tier matches the OCR'd tier."""
        raw = re.sub(r"\s+", " ", raw).strip()
        if not choices or not raw:
            return raw, 0.0
        hits = process.extract(raw, choices, scorer=fuzz.ratio, limit=8)
        t = tier(raw)
        same = [h for h in hits if tier(h[0]) == t]
        best = (same or hits)[0]
        if same and hits[0][1] - same[0][1] > 6:
            best = hits[0]  # tier digit itself was probably misread
        return best[0], float(best[1])


NIGHTFARERS = ("Wylder", "Guardian", "Ironeye", "Duchess", "Raider", "Revenant", "Recluse",
               "Executor", "Scholar", "Undertaker")
TAG_OCR_RE = re.compile(r"^\W*(" + "|".join(NIGHTFARERS) + r")\W*\s")


def clean_ocr(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = TAG_OCR_RE.sub(r"[\1] ", text)  # "(Guardian)", "{Recluse}", "| Wylder]" -> [Name]
    text = text.replace("|", "")
    text = re.sub(r"^[^\w\[]+", "", text)  # stray icon glyphs
    return re.sub(r"\s+", " ", text).strip()


def color_from_icon(bgr):
    b, g, r = bgr
    hue = int(cv2.cvtColor(np.uint8([[[b, g, r]]]), cv2.COLOR_BGR2HSV)[0, 0, 0]) * 2
    if hue < 20 or hue >= 330:
        return "Red"
    if hue < 70:
        return "Yellow"
    if hue < 170:
        return "Green"
    return "Blue"


def group_lines(raw: RawRelic, vocab: "Vocab"):
    """-> [(effect_text, curse_text | None, first_line, icon_bgr)] in OCR form.

    A line with a slot icon starts an effect. A line without one either continues the
    effect (a wrapped line) or is its curse; once a curse has started, it continues the
    curse. Curses are pale blue, but on some recordings white text reads nearly as blue,
    so the text decides first:
      - a line starting in lowercase continues a sentence ("expedition", "is low"),
      - a known curse is a curse,
      - a line that completes a known effect continues it,
      - otherwise the color decides.
    """
    def known_effect(t):
        return vocab.accepts(t, vocab.effects) or vocab.knows(t, vocab.unconfirmed)

    groups = []  # [effect_text, curse_text | None, first_line, icon_bgr]
    for ln in raw.lines:
        t = clean_ocr(ln.text)
        if ln.has_icon or not groups:
            groups.append([t, None, t, ln.icon_bgr])
            continue
        effect, curse, _, _ = groups[-1]
        if curse is not None:
            groups[-1][1] = f"{curse} {t}"  # wrapped curse
            continue
        if t[:1].islower():
            is_curse = False
        elif vocab.knows(t, vocab.curses):
            is_curse = True
        elif known_effect(f"{effect} {t}"):
            is_curse = False
        else:
            is_curse = ln.blue
        if is_curse:
            groups[-1][1] = t
        else:
            groups[-1][0] = f"{effect} {t}"
    return [tuple(g) for g in groups]


def learn_vocab(raws, vocab: Vocab, min_count=3):
    """Add texts this scan read identically >= min_count times and that match nothing known.

    The game font is clean, so a string tesseract produces the same way on several relics is
    almost surely the real text (e.g. effects the previous DB only had as unverified).
    """
    names, effects, curses = defaultdict(int), defaultdict(int), defaultdict(int)
    for raw in raws:
        names[clean_ocr(raw.name)] += 1
        for e, c, _, _ in group_lines(raw, vocab):
            effects[e] += 1
            if c:
                curses[c] += 1
    learned = {}
    for attr, counts in (("names", names), ("effects", effects), ("curses", curses)):
        known = getattr(vocab, attr)
        new = [t for t, n in counts.items()
               if n >= min_count and len(t) >= 4 and not vocab.knows(t, known)
               and (attr != "names" or re.fullmatch(r"(?:[A-Z][a-z']+ ?){2,}", t))]
        setattr(vocab, attr, sorted(set(known) | set(new)))
        learned[attr] = new
    return learned


def hp_fp_from_icon(text, icon_bgr, vocab, flags):
    """"HP ..." and "FP ..." effects differ by one letter, but their slot icons differ in
    color: HP red (R - B ~ -3..8), FP blue (~ -35..-23). The icon decides; text that
    contradicts it is switched when the switched text is known, else flagged."""
    word = text.split(" ", 1)[0]
    if word not in ("HP", "FP") or not any(icon_bgr):
        return text
    b, _, r = icon_bgr
    want = "HP" if r - b > HP_FP_ICON_SPLIT else "FP"
    if word == want:
        return text
    other = want + text[2:]
    if vocab.accepts(other, vocab.effects):
        return other
    flags.append(f"unverified_effect:{text} (icon says {want})")
    return text


def complete_wrapped(head, joined, vocab):
    """A wrapped effect whose second line is garbled ("... active ups" + "uuiek power"):
    the known effect its first line begins, if exactly one has the same word count."""
    hw, n = head.split(), len(joined.split())
    found = {
        t for t in vocab.effects
        if len(t.split()) == n and len(t.split()) > len(hw)
        and close_enough(head, " ".join(t.split()[: len(hw)]), vocab.words())
    }
    return found.pop() if len(found) == 1 else None


def build_relic(raw: RawRelic, vocab: Vocab):
    flags = []

    def resolve(raw_text, choices, flag):
        """Vocabulary text when the match is close; otherwise the raw OCR text, flagged.
        (The nearest vocabulary text would usually be a different effect: "Improved Reaper
        Attack Power" is nearest to "Improved Spear Attack Power".)"""
        text, score = vocab.snap(raw_text, choices)
        if close_enough(raw_text, text, vocab.words()):
            return text, max(score, SNAP_OK)
        if flag != "unverified_name" and vocab.fits_pattern(raw_text, choices):
            choices.append(raw_text)  # a new text read cleanly; later reads snap to it
            return raw_text, SNAP_OK
        flags.append(f"{flag}:{raw_text}")
        return raw_text, score

    name, nscore = resolve(clean_ocr(raw.name), vocab.names, "unverified_name")
    effects, scores = [], []
    for raw_eff, raw_c, head, icon_bgr in group_lines(raw, vocab):
        if head != raw_eff and not vocab.accepts(raw_eff, vocab.effects):
            raw_eff = complete_wrapped(head, raw_eff, vocab) or raw_eff
        raw_eff = hp_fp_from_icon(raw_eff, icon_bgr, vocab, flags)
        if not vocab.knows(raw_eff, vocab.effects):
            # two independent readers (previous scan + tesseract) agreeing settles it
            other, _ = vocab.snap(raw_eff, vocab.unconfirmed)
            if (Levenshtein.distance(raw_eff, other) <= 1
                    and close_enough(raw_eff, other, vocab.words())):
                raw_eff = other
                vocab.effects = sorted({*vocab.effects, other})
        text, s = resolve(raw_eff, vocab.effects, "unverified_effect")
        curse = None
        if raw_c:
            curse, cs = resolve(raw_c, vocab.curses, "unverified_curse")
            s = min(s, cs)
        effects.append({"text": text, "curse": curse})
        scores.append(s)

    kind = "deep" if name.startswith("Deep ") else "standard"
    color = next((c for w, c in COLOR_WORDS.items() if f" {w} " in f" {name} "), None)
    if color is None and name in vocab.name_attrs:
        color, kind = vocab.name_attrs[name]
    if color is None:
        # unique relic not seen before: its icon has no clear gem color to read
        color = color_from_icon(raw.icon_bgr)
        flags.append(f"unverified_color:{color}")
    tags = {m.group(1) for e in effects if (m := TAG_RE.match(e["text"]))}
    return {
        "name": name,
        "color": color,
        "kind": kind,
        "effects": effects,
        "nightfarer": next(iter(tags)) if len(tags) == 1 else (sorted(tags)[0] if tags else None),
        "confidence": round(min([nscore, *scores]) / 100, 2),
        "flags": flags,
    }


_WORKER_VOCAB = None


def _init_worker(vocab):
    global _WORKER_VOCAB
    _WORKER_VOCAB = vocab


def _ocr_job(args):
    """OCR a relic's best frame. When tesseract is unsure, or the reading has text the
    vocabulary does not know (a confident misread: "tipon" for "upon"), also read its other
    frames and same-panel frames of other runs, and if all of those are in doubt, read the
    sharpest ones again with each PREP_VARIANT (-> main readings, alternate readings)."""
    k, frames, alternates, shape = args

    def doubtful(raw):
        return (not raw.lines or raw.min_conf() < RETRY_CONF
                or bool(build_relic(raw, _WORKER_VOCAB)["flags"]))

    raws = [read_panel(uncrop(frames[0], shape))]
    alts = []
    if doubtful(raws[0]):
        raws += [read_panel(uncrop(f, shape)) for f in frames[1:]]
        alts = [read_panel(uncrop(f, shape)) for f in alternates]
        # still unsure: read the sharpest frames again, prepared other ways
        if all(doubtful(r) for r in raws + alts):
            for variant in range(1, len(PREP_VARIANTS)):
                for f, into in ((frames[0], raws), *((a, alts) for a in alternates[:1])):
                    into.append(read_panel(uncrop(f, shape), variant))
                if not doubtful(raws[-1]) or (alts and not doubtful(alts[-1])):
                    break
    return k, raws, alts


def pick_reading(raws, alts, vocab):
    """Best reading of a relic: most cleanly read effects, then fewest flags, then highest
    confidence. Alternate-run readings are considered only when the main readings are
    flagged."""
    def quality(x):
        # A blurred line can be missed but not invented, so cleanly read effects count
        # first; a reading that dropped a line must not win on having fewer flags.
        bad = {f.split(":", 1)[1] for f in x["flags"]}
        clean = sum(1 for e in x["effects"] if e["text"] not in bad and e["curse"] not in bad)
        return (clean, -len(x["flags"]), x["confidence"])

    built = [build_relic(r, vocab) for r in raws if r.name.strip() and r.lines]
    if not built:
        return None
    best = max(built, key=quality)
    if best["flags"]:
        for r in alts:
            if r.name.strip() and r.lines:
                x = build_relic(r, vocab)
                if quality(x) > quality(best):
                    best = x
    return best


# --- 4. DB assembly + id reuse --------------------------------------------------------
def content_key(x):
    return (x["name"], x["color"], x["kind"], tuple((e["text"], e["curse"]) for e in x["effects"]))


def signature(x):
    return hashlib.sha256(json.dumps(content_key(x)).encode()).hexdigest()[:16]


def same_relic(a, b):
    """Close enough to be the same relic despite OCR/scan noise in either DB."""
    if (a["name"], a["color"], a["kind"]) != (b["name"], b["color"], b["kind"]):
        return False
    if len(a["effects"]) != len(b["effects"]):
        return False
    for ea, eb in zip(a["effects"], b["effects"]):
        if fuzz.ratio(ea["text"], eb["text"]) < 85 or tier(ea["text"]) != tier(eb["text"]):
            return False
        if (ea["curse"] is None) != (eb["curse"] is None):
            return False
        if ea["curse"] and fuzz.ratio(ea["curse"], eb["curse"]) < 85:
            return False
    return True


def assign_ids(new, prev_db, same_video=False):
    """Reuse previous relic_ids: exact content first, then fuzzy, then (same_video only)
    same name at the same moment. Returns (ids, olds, next_relic_id)."""
    prev = [r for r in prev_db.get("relics", [])]
    by_key = defaultdict(list)
    for r in sorted(prev, key=lambda r: r["relic"].get("start_s", 0)):
        by_key[content_key(r["relic"])].append(r)
    ids, olds = [None] * len(new), [None] * len(new)
    for k, x in enumerate(new):
        bucket = by_key.get(content_key(x))
        if bucket:
            olds[k] = bucket.pop(0)
    used = {id(o) for o in olds if o}
    left = defaultdict(list)
    for r in prev:
        if id(r) not in used:
            left[r["relic"]["name"]].append(r)
    for k, x in enumerate(new):
        if olds[k] is None:
            for j, r in enumerate(left.get(x["name"], [])):
                if same_relic(x, r["relic"]):
                    olds[k] = left[x["name"]].pop(j)
                    break
    # last resort, for a misread relic: same name and effect count at the same moment of
    # the same recording. Only valid when the previous DB was scanned from this video:
    # in another recording the same moment shows a different relic.
    for k, x in enumerate(new if same_video else ()):
        if olds[k] is None:
            for j, r in enumerate(left.get(x["name"], [])):
                y = r["relic"]
                if (len(y["effects"]) == len(x["effects"])
                        and abs(y.get("start_s", -9) - x["start_s"]) <= SAME_MOMENT_S):
                    olds[k] = left[x["name"]].pop(j)
                    break
    # Deleted relics leave no trace in prev, so new ids start from the stored high-water
    # mark, or past the highest id present if that is higher (a DB from before the mark).
    nums = [int(r["relic_id"][1:]) for r in prev if r["relic_id"][1:].isdigit()]
    nxt = max(prev_db.get("next_relic_id", 1), max(nums, default=0) + 1)
    for k in range(len(new)):
        if olds[k]:
            ids[k] = olds[k]["relic_id"]
        else:
            ids[k] = f"R{nxt:05d}"
            nxt += 1
    return ids, olds, nxt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--prev", type=Path, default=Path("mfk-relicdb.json"),
                    help="previous DB: vocabulary + relic_ids to reuse (default: %(default)s)")
    ap.add_argument("--fixed", type=Path, default=Path(__file__).resolve().parent.parent
                    / "reference" / "fixed-relics.json",
                    help="fixed-relic reference, used as vocabulary (default: %(default)s)")
    ap.add_argument("--same-video", action="store_true",
                    help="--prev was scanned from this same video: also match misread relics "
                         "to it by timestamp")
    ap.add_argument("--min-effects", type=int, default=1,
                    help="drop relics with fewer effects (default: %(default)s, keep all)")
    ap.add_argument("--source", default=None, help="recorded as scans[].source (default: video path)")
    ap.add_argument("--debug-dir", type=Path, help="write one panel crop per relic here")
    ap.add_argument("-j", "--jobs", type=int, default=None)
    args = ap.parse_args()

    prev_db = json.loads(args.prev.read_text()) if args.prev and args.prev.exists() else {}
    vocab = Vocab.from_db(prev_db)
    if args.fixed and args.fixed.exists():
        vocab.add_fixed(json.loads(args.fixed.read_text())["relics"])
    print(f"vocab: {len(vocab.names)} names, {len(vocab.effects)} effects, "
          f"{len(vocab.curses)} curses from {args.prev} and {args.fixed}", file=sys.stderr)

    cap, fps, shape = open_video(args.video)
    if args.debug_dir:
        args.debug_dir.mkdir(parents=True, exist_ok=True)
    # Workers OCR each relic while the video is still being decoded. A bounded number of
    # relics are in flight, so their frames don't pile up in memory.
    workers = args.jobs or os.cpu_count() or 1
    segs, readings, pending = [], {}, set()

    def collect(done):
        for fut in done:
            k, raws, alts = fut.result()
            readings[k] = (raws, alts)

    with ProcessPoolExecutor(workers, initializer=_init_worker, initargs=(vocab,)) as ex:
        for k, sg in enumerate(segment_video(cap)):
            if args.debug_dir:
                cv2.imwrite(str(args.debug_dir / f"{k:05d}_{sg.start_f / fps:08.2f}.png"),
                            crop(uncrop(sg.frames[0], shape), PANEL))
            pending.add(ex.submit(_ocr_job, (k, sg.frames, sg.alternates, shape)))
            sg.frames = sg.alternates = None
            segs.append(sg)
            if len(pending) >= 4 * workers:
                done, pending = wait(pending, return_when=FIRST_COMPLETED)
                collect(done)
        collect(wait(pending)[0])
    print(f"relics (cursor steps): {len(segs)} at {fps:.2f} fps", file=sys.stderr)
    readings = [readings[k] for k in range(len(segs))]
    learned = learn_vocab([raws[0] for raws, _ in readings], vocab)
    for attr, texts in learned.items():
        for t in texts:
            print(f"learned {attr[:-1]}: {t}", file=sys.stderr)

    relics = []
    for sg, (raws, alts) in zip(segs, readings):
        x = pick_reading(raws, alts, vocab)
        if x is None:
            print(f"warning: unreadable panel at {sg.start_f / fps:.2f}s", file=sys.stderr)
            continue
        x["start_s"] = round(sg.start_f / fps, 3)
        x["end_s"] = round((sg.end_f + 1) / fps, 3)
        relics.append(x)
    total = len(relics)
    relics = [x for x in relics if len(x["effects"]) >= args.min_effects]

    scan_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    ids, olds, next_relic_id = assign_ids(relics, prev_db, args.same_video)
    # A flagged reading of a relic the previous DB has: its text there is better than a
    # garbled read ("Staring dimament inflicts poiyan" for "Starting armament inflicts poison").
    words = vocab.words()

    def garbled_text(flag):
        """The flagged text, if it holds a non-word (a misread, not an unseen text)."""
        text = re.sub(r" \(icon says \w+\)$", "", flag.split(":", 1)[1])
        return text if any(w not in words for w in text.split()) else None

    # Only garbled parts are replaced, one effect or curse at a time: a reading of real
    # words is an unseen text, and the previous DB can be the one that is wrong (it had
    # "FP" for "HP Restoration upon ... Attacks" on 26 relics).
    for old, x in zip(olds, relics):
        bad = {t for f in x["flags"] if (t := garbled_text(f))}
        if not (old and bad and same_relic(x, old["relic"])):
            continue
        fixed = []
        for e, o in zip(x["effects"], old["relic"]["effects"]):
            for part in ("text", "curse"):
                if e[part] in bad:
                    fixed.append(f"{e[part]} -> {o[part]}")
                    e[part] = o[part]
        x["flags"] = [f for f in x["flags"] if garbled_text(f) not in bad]
        print(f"misread {old['relic_id']} at {x['start_s']:.2f}s, took previous text: "
              + " | ".join(fixed), file=sys.stderr)
    out = []
    for rid, old, x in zip(ids, olds, relics):
        x = {k: x[k] for k in ("name", "color", "kind", "effects", "nightfarer",
                               "start_s", "end_s", "confidence", "flags")}
        out.append({
            "relic_id": rid,
            "relic": x,
            "status": "active",
            "first_seen_scan": old["first_seen_scan"] if old else scan_id,
            "last_seen_scan": scan_id,
            "notes": old.get("notes", "") if old else "",
            "signature": signature(x),
        })
    reused = sum(1 for o in olds if o)
    db = {
        "version": 1,
        "next_relic_id": next_relic_id,
        "relics": out,
        "scans": [{
            "scan_id": scan_id,
            "source": args.source or str(args.video),
            "created_at": dt.datetime.now().astimezone().isoformat(),
            "model": f"scan_relics.py/tesseract-{tesserocr.tesseract_version().split()[1]}",
            "relic_count": total,
            "added": len(out) - reused,
            "reactivated": 0,
            "missing": len(prev_db.get("relics", [])) - reused,
            "unchanged": reused,
        }],
    }
    args.out.write_text(json.dumps(db, indent=2, ensure_ascii=False) + "\n")
    flagged = sum(1 for r in out if r["relic"]["flags"])
    print(f"relics on screen: {total}; kept (>= {args.min_effects} effects): {len(out)}; "
          f"ids reused: {reused}; new ids: {len(out) - reused}; flagged: {flagged}", file=sys.stderr)


if __name__ == "__main__":
    main()
