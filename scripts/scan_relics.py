# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["opencv-python-headless", "numpy", "pytesseract", "rapidfuzz"]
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
     moment of the same recording); other relics get ids after the previous maximum.

Layout coordinates are for a 1280x714 recording; other sizes are scaled proportionally.
Run with --debug-dir to see the panel crop read for every relic.

Usage:
  uv run scripts/scan_relics.py mfk-relic.mp4 -o new-relicdb.json \
      [--prev mfk-relicdb.json] [--min-effects N] [--debug-dir DIR] [--source URL]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field, replace
from pathlib import Path

import cv2
import numpy as np
import pytesseract
from rapidfuzz import fuzz, process
from rapidfuzz.distance import Levenshtein

# --- layout, in 1280x714 reference pixels: (x0, y0, x1, y1) ---------------------------
REF_W, REF_H = 1280, 714
PANEL = (712, 508, 1235, 662)  # name + effect lines
NAME = (712, 508, 1235, 534)
BODY = (739, 534, 1235, 662)  # starts right of the slot icons
ICON = (620, 495, 705, 588)  # big relic icon (color fallback)
SLOT_ICON_X = (717, 739)  # small per-effect icon left of each effect line

CHANGE_THRESHOLD = 0.5  # mean abs diff (0-255) of downscaled panel between frames

SNAP_OK = 92  # confidence (fuzz.ratio) recorded for a text snapped to the vocabulary
SNAP_MAX_EDITS = 4  # more edits than this is a different text ("Magma Shot" vs "Night Shard")
SAME_MOMENT_S = 0.3  # max start-time gap for matching a misread relic to the previous DB
RETRY_CONF = 85
SAME_PANEL_SCORE = 75  # per-effect similarity for an alternate frame to count as the same relic  # read the second-best frame too if any line is below this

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
MIN_ALT_RUN = 2  # shorter stable runs are transitions, not worth reading
MAX_ALTERNATES = 3


@dataclass
class Segment:
    """One relic: its frame span and the best frames to read it from (best first)."""

    start_f: int
    end_f: int  # inclusive
    frames: list  # KEEP-sized crops from the longest stable panel run, sharpest first
    # sharpest frame of each other stable run, sharpest first: read only when the main
    # frames are unclear (the video can sit blurred, then sharpen without a cursor move)
    alternates: list = field(default_factory=list)


def cursor_cell(gray) -> int:
    """Index (row * GRID_COLS + col) of the highlighted grid cell, or -1."""
    h, w = gray.shape
    sx, sy = w / REF_W, h / REF_H
    ii = cv2.integral(gray)

    def box(x0, y0, x1, y1):
        return ii[y1, x1] - ii[y0, x1] - ii[y1, x0] + ii[y0, x0]

    vals = []
    for r in range(GRID_ROWS):
        for c in range(GRID_COLS):
            cx, cy = (GRID_X0 + c * GRID_DX) * sx, (GRID_Y0 + r * GRID_DY) * sy
            o0, o1 = (CURSOR_HALF + 2) * sx, (CURSOR_HALF + 3) * sx
            i0, i1 = (CURSOR_HALF - 3) * sx, (CURSOR_HALF - 2) * sx
            outer = box(int(cx - o0), int(cy - o0), int(cx + o1), int(cy + o1))
            inner = box(int(cx - i0), int(cy - i0), int(cx + i1), int(cy + i1))
            area = (int(cx + o1) - int(cx - o0)) ** 2 - (int(cx + i1) - int(cx - i0)) ** 2
            vals.append((outer - inner) / max(area, 1))
    vals = np.array(vals)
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


def segment_video(path: Path) -> tuple[list[Segment], float, tuple[int, int]]:
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        sys.exit(f"cannot open {path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    segs: list[Segment] = []
    relic_start = 0
    runs = []  # stable panel runs in the current relic: [length, [(sharpness, crop)]]
    prev_sig, last_cell, i = None, -1, 0

    def close_relic(end_i):
        if not runs:
            return
        # Read the longest stable run. Other runs are fades, flicker, or the next relic's
        # panel appearing just before the cursor is seen to move, so the retry frame comes
        # from the same run.
        best = max(runs, key=lambda r: r[0])
        # sharpest first: a slow cross-fade can stay under CHANGE_THRESHOLD per frame
        kept = sorted(best[1], key=lambda sf: -sf[0])
        others = sorted((max(r[1], key=lambda sf: sf[0]) for r in runs
                         if r is not best and r[0] >= MIN_ALT_RUN), key=lambda sf: -sf[0])
        segs.append(Segment(relic_start, end_i, [f for _, f in kept[:2]],
                            [f for _, f in others[:MAX_ALTERNATES]]))

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cell = cursor_cell(gray.astype(np.float32))
        sig = cv2.resize(crop(gray, PANEL), (128, 36)).astype(np.float32)
        new_relic = cell >= 0 and last_cell >= 0 and advanced(last_cell, cell)
        if cell >= 0:
            last_cell = cell
        if new_relic:
            close_relic(i - 1)
            relic_start, runs = i, []
        if (new_relic or not runs or prev_sig is None
                or float(np.abs(sig - prev_sig).mean()) > CHANGE_THRESHOLD):
            runs.append([0, []])
        run = runs[-1]
        run[0] += 1
        run[1].append((sharpness(gray), crop(frame, KEEP).copy()))
        if len(run[1]) > 16:  # a sample of the run is enough; bound memory
            run[1] = run[1][::2]
        prev_sig, i = sig, i + 1
    close_relic(i - 1)
    shape = (int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)), int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)))
    cap.release()
    return segs, fps, shape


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


@dataclass
class RawRelic:
    name: str
    lines: list[Line]
    icon_bgr: tuple[float, float, float]
    name_conf: float = 0.0

    def min_conf(self):
        return min([self.name_conf, *(ln.conf for ln in self.lines)])


def prep(img_bgr):
    """Light text on dark background -> dark text on light, upscaled and padded."""
    v = img_bgr.max(axis=2)
    v = cv2.resize(v, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    v = 255 - cv2.normalize(v, None, 0, 255, cv2.NORM_MINMAX)
    # tesseract misreads glyphs touching the image edge; pad with the background level
    bg = int(np.median(v))
    return cv2.copyMakeBorder(v, 24, 24, 24, 24, cv2.BORDER_CONSTANT, value=bg)


def text_rows(img_bgr, min_h=5, pad=3, max_gap=0):
    """Horizontal bands holding text: [(y0, y1)] in crop px.

    Found from the row profile of bright pixels; this keeps tesseract from merging or
    splitting lines on its own, which it does on this layout now and then.
    """
    v = img_bgr.max(axis=2)
    thr, _ = cv2.threshold(v, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    on = (v > max(thr, np.median(v) + 30)).sum(axis=1) >= 1
    runs, y = [], 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]:
                y += 1
            if runs and y0 - runs[-1][1] <= max_gap:
                runs[-1][1] = y
            else:
                runs.append([y0, y])
        y += 1
    return [(max(y0 - pad, 0), min(y1 + pad, len(on))) for y0, y1 in runs if y1 - y0 >= min_h]


def ocr_line(img_bgr):
    """One text line -> (text, x0, x1, conf) in crop px, or None."""
    data = pytesseract.image_to_data(
        prep(img_bgr), config="--psm 7", output_type=pytesseract.Output.DICT
    )
    ks = [k for k, w in enumerate(data["text"]) if w.strip()]
    if not ks:
        return None
    x0 = max(min(data["left"][k] for k in ks) - 24, 0) // 3
    x1 = (max(data["left"][k] + data["width"][k] for k in ks) - 24) // 3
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


def read_panel(frame) -> RawRelic:
    h, w = frame.shape[:2]
    got = ocr_line(crop(frame, NAME))
    name, name_conf = (got[0], got[3]) if got else ("", 0.0)

    body = crop(frame, BODY)
    bx0, by0, _, _ = scaled(BODY, w, h)
    ix0, _, ix1, _ = scaled((SLOT_ICON_X[0], 0, SLOT_ICON_X[1], 0), w, h)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    lines = []
    for y0, y1 in text_rows(body):
        got = ocr_line(body[y0:y1])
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
        if has_icon and conf < 40:
            continue  # an empty slot's box + "-" read as noise; short wrapped words
            # ("is low") also get low confidence, but have no icon
        lines.append(Line(text, ay0, is_blue(body[y0:y1, x0:x1]), has_icon, conf))
    icon = crop(frame, ICON)
    hsv = cv2.cvtColor(icon, cv2.COLOR_BGR2HSV)
    mask = (hsv[..., 1] > 90) & (hsv[..., 2] > 90)
    icon_bgr = tuple(float(c) for c in (icon[mask].mean(axis=0) if mask.any() else (0, 0, 0)))
    return RawRelic(name, lines, icon_bgr, name_conf)


# --- 3. vocabulary snapping -----------------------------------------------------------
def close_enough(raw, text):
    """Is the vocabulary text a plausible misread-fix of the OCR text?

    OCR errors are scattered letters ("Accack", "Faich", "Reiiced"); a different effect
    differs in a whole word ("Spears"/"Axes", "Magma Shot"/"Night Shard"). So: few edits
    overall, and no single word changed by more than one letter (two for words of 5+
    letters). Weapon classes differ by more: Spears/Axes, Bows/Claws, Halberds/Hammers.
    When OCR merged or split words ("arstart" for "at start"), compare with spaces removed.
    """
    if raw == text:
        return True
    if Levenshtein.distance(raw, text) > SNAP_MAX_EDITS:
        return False
    rw, tw = raw.split(), text.split()
    if len(rw) != len(tw):
        return Levenshtein.distance(raw.replace(" ", ""), text.replace(" ", "")) <= 2
    return all(Levenshtein.distance(a, b) <= (2 if len(b) >= 5 else 1) for a, b in zip(rw, tw))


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

    @classmethod
    def knows(cls, raw, choices):
        """Does raw match a vocabulary entry closely enough to be snapped to it?"""
        text, _ = cls.snap(raw, choices)
        return close_enough(raw, text)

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


def group_lines(raw: RawRelic):
    """-> [(effect_text, curse_text | None)] in OCR form.

    An icon line starts an effect; a blue line is its curse; other white lines wrap.
    """
    groups = []  # [effect_lines, curse_lines]
    for ln in raw.lines:
        if ln.blue and groups:
            groups[-1][1].append(ln)
        elif ln.has_icon or not groups:
            groups.append([[ln], []])
        elif groups[-1][1]:
            groups[-1][1].append(ln)  # wrapped curse
        else:
            groups[-1][0].append(ln)

    def text(lns):
        return clean_ocr(" ".join(ln.text for ln in lns)) if lns else None

    return [(text(e), text(c)) for e, c in groups]


def learn_vocab(raws, vocab: Vocab, min_count=3):
    """Add texts this scan read identically >= min_count times and that match nothing known.

    The game font is clean, so a string tesseract produces the same way on several relics is
    almost surely the real text (e.g. effects the previous DB only had as unverified).
    """
    names, effects, curses = defaultdict(int), defaultdict(int), defaultdict(int)
    for raw in raws:
        names[clean_ocr(raw.name)] += 1
        for e, c in group_lines(raw):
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


def build_relic(raw: RawRelic, vocab: Vocab):
    flags = []

    def resolve(raw_text, choices, flag):
        """Vocabulary text when the match is close; otherwise the raw OCR text, flagged.
        (The nearest vocabulary text would usually be a different effect: "Improved Reaper
        Attack Power" is nearest to "Improved Spear Attack Power".)"""
        text, score = vocab.snap(raw_text, choices)
        if close_enough(raw_text, text):
            return text, max(score, SNAP_OK)
        flags.append(f"{flag}:{raw_text}")
        return raw_text, score

    # a blurred curse line can fail the blue test; a line that is exactly a known curse is one
    lines = [
        replace(ln, blue=True)
        if not ln.blue and not ln.has_icon and vocab.knows(clean_ocr(ln.text), vocab.curses)
        else ln
        for ln in raw.lines
    ]
    raw = replace(raw, lines=lines)
    name, nscore = resolve(clean_ocr(raw.name), vocab.names, "unverified_name")
    effects, scores = [], []
    for raw_eff, raw_c in group_lines(raw):
        if raw_c and not vocab.knows(raw_c, vocab.curses):
            # a short wrapped word ("enemy") can pass the blue test; keep it with its effect
            # when that reads better
            joined = f"{raw_eff} {raw_c}"
            if vocab.snap(joined, vocab.effects)[1] > vocab.snap(raw_eff, vocab.effects)[1]:
                raw_eff, raw_c = joined, None
        if not vocab.knows(raw_eff, vocab.effects):
            # two independent readers (previous scan + tesseract) agreeing settles it
            other, _ = vocab.snap(raw_eff, vocab.unconfirmed)
            if Levenshtein.distance(raw_eff, other) <= 1:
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


def _ocr_job(args):
    """OCR a relic's best frame. When tesseract is unsure, also its second-best frame and
    the sharpest frame of each other stable run (-> main readings, alternate readings)."""
    k, frames, alternates, shape = args
    raws = [read_panel(uncrop(frames[0], shape))]
    alts = []
    if not raws[0].lines or raws[0].min_conf() < RETRY_CONF:
        raws += [read_panel(uncrop(f, shape)) for f in frames[1:]]
        alts = [read_panel(uncrop(f, shape)) for f in alternates]
    return k, raws, alts


def similar_text(a, b):
    """Loose match for one garbled and one clean read of the same line."""
    return max(fuzz.ratio(a, b), fuzz.partial_ratio(a, b)) >= SAME_PANEL_SCORE


def same_panel(a, b):
    """Could two readings be the same relic? Guards alternate runs, which can hold the
    neighbouring relic's panel (it shows a frame or two before the cursor is seen to move)."""
    return (a["name"] == b["name"] and len(a["effects"]) == len(b["effects"])
            and all(similar_text(ea["text"], eb["text"])
                    for ea, eb in zip(a["effects"], b["effects"])))


def pick_reading(raws, alts, vocab):
    """Best reading of a relic: fewest flags, then highest confidence. Alternate-run
    readings count only when they look like the same relic as the main reading."""
    def quality(x):
        return (-len(x["flags"]), x["confidence"])

    built = [build_relic(r, vocab) for r in raws if r.name.strip() and r.lines]
    if not built:
        return None
    best = max(built, key=quality)
    if best["flags"]:
        for r in alts:
            if r.name.strip() and r.lines:
                x = build_relic(r, vocab)
                if same_panel(best, x) and quality(x) > quality(best):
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


def assign_ids(new, prev_db):
    """Reuse previous relic_ids: exact content first, then fuzzy, then same moment."""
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
    # the same recording (only matches when the previous DB came from this video)
    for k, x in enumerate(new):
        if olds[k] is None:
            for j, r in enumerate(left.get(x["name"], [])):
                y = r["relic"]
                if (len(y["effects"]) == len(x["effects"])
                        and abs(y.get("start_s", -9) - x["start_s"]) <= SAME_MOMENT_S):
                    olds[k] = left[x["name"]].pop(j)
                    break
    nums = [int(r["relic_id"][1:]) for r in prev if r["relic_id"][1:].isdigit()]
    nxt = max(nums, default=0) + 1
    for k in range(len(new)):
        if olds[k]:
            ids[k] = olds[k]["relic_id"]
        else:
            ids[k] = f"R{nxt:05d}"
            nxt += 1
    return ids, olds


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--prev", type=Path, default=Path("mfk-relicdb.json"),
                    help="previous DB: vocabulary + relic_ids to reuse (default: %(default)s)")
    ap.add_argument("--fixed", type=Path, default=Path(__file__).resolve().parent.parent
                    / "reference" / "fixed-relics.json",
                    help="fixed-relic reference, used as vocabulary (default: %(default)s)")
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

    segs, fps, shape = segment_video(args.video)
    print(f"relics (cursor steps): {len(segs)} at {fps:.2f} fps", file=sys.stderr)
    if args.debug_dir:
        args.debug_dir.mkdir(parents=True, exist_ok=True)
        for k, sg in enumerate(segs):
            cv2.imwrite(str(args.debug_dir / f"{k:05d}_{sg.start_f / fps:08.2f}.png"),
                        crop(uncrop(sg.frames[0], shape), PANEL))

    readings = [None] * len(segs)
    jobs = ((k, sg.frames, sg.alternates, shape) for k, sg in enumerate(segs))
    with ProcessPoolExecutor(args.jobs) as ex:
        for k, raws, alts in ex.map(_ocr_job, jobs, chunksize=8):
            readings[k] = (raws, alts)
    for sg in segs:
        sg.frames = sg.alternates = None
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
    ids, olds = assign_ids(relics, prev_db)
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
        "relics": out,
        "scans": [{
            "scan_id": scan_id,
            "source": args.source or str(args.video),
            "created_at": dt.datetime.now().astimezone().isoformat(),
            "model": f"scan_relics.py/tesseract-{pytesseract.get_tesseract_version()}",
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
