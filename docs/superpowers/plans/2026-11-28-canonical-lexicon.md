# Canonical Relic Lexicon Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the scanner's previous-DB vocabulary with one canonical lexicon of every relic effect and curse, generated from the game's own tables.

**Architecture:**
- A stdlib script downloads pinned game-data exports, validates them, merges a hand-kept patch file, and writes `reference/lexicon.json`.
- `scan_relics.py` and `audit_scan.py` build their `Vocab` from that file plus `fixed-relics.json`, and no longer learn or accept texts that aren't in it.

**Tech Stack:** Python 3.12 via `uv`, stdlib `unittest`. The scanner keeps its PEP 723 deps (opencv, numpy, tesserocr, rapidfuzz).

**Spec:** `docs/superpowers/specs/2026-11-28-canonical-lexicon-design.md`

## Global Constraints

- Work in the jj workspace `/Users/mfk/dev/nightreign-lexicon`, based on `pvswwluy`. The videos and the live DB are read from `/Users/mfk/dev/nightreign/` by absolute path. Never write into that directory.
- Run all Python through `uv run`. `build_lexicon.py` and its tests are stdlib-only.
- Source: `https://raw.githubusercontent.com/ParaphrazeTutorials/nightreign-data-tools/dafcb2de9837b58cef64960b672d21e3841b0abe/` + `Data/reliquary.json` and `downloads/reliquary/gamefiles/AttachEffectName.csv` (`ID,Text,Source`, utf-8-sig).
- Lexicon texts are the game text verbatim, trailing periods included. Kind map: `Standard`→`standard`, `Depth Of Night`→`deep`, `Both`→`both`. Curses are rows with `Curse == "1"`.
- Finish each task with `jj commit -m "..."` in the workspace, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Never push.

## Review Focus

- **Fixed-relic effects missing from `reliquary.json`.** There are 24 of them, such as "Switching Weapons Boosts Attack Power". They must still be in the lexicon, or every remembrance relic gets flagged. Task 1 test: `test_fixed_only_effects_included`.
- **A `replace` patch whose old text isn't in the source.** It must fail loudly, not silently add a text. Task 1 test: `test_replace_unknown_old_fails`.
- **Unseen-but-plausible OCR text** (the old `fits_pattern` path). It must now come out flagged, not accepted. Task 2 test: `test_unknown_family_member_is_flagged`.
- **HP/FP icon switching.** It must still switch to the other text when that text is in the lexicon. Task 2 test: `test_hp_fp_switch_uses_lexicon`.
- **Stale committed lexicon.** `--check` must exit 1 when the regenerated output differs. Task 1 test: `test_check_detects_stale`.

---

### Task 1: Lexicon generator, patches, and committed lexicon

**Files:**
- Create: `scripts/build_lexicon.py`
- Create: `reference/lexicon-patches.json`
- Create (generated): `reference/lexicon.json`
- Modify: `reference/fixed-relics.json`. Fix two texts to the game's wording: `HP Restored when using medicinal boluses, etc.` → `HP restored when using medicinal boluses, etc.`, and `Max HP increased for each great enemy defeated at a Great Church` → `…Great Church.`
- Test: `tests/test_lexicon.py`

**Interfaces:**
- Produces:
  - `build(reliquary: list[dict], effect_names: set[str], fixed: list[dict], patches: dict, source: dict) -> dict`. Returns the lexicon dict. Raises `ValueError` naming the offending text.
  - `load_lexicon(path: Path) -> dict`.
  - CLI: `uv run scripts/build_lexicon.py [--out reference/lexicon.json] [--check]`.
- Lexicon shape:
  - `{"version": 1, "source": {"repo", "commit", "game_files_date": "2025-12-29"}, "effects": [...], "curses": [str, ...]}`.
  - Each effect is `{"text", "kind", "nightfarer", "category", "self_stacking", "rollable", "source"}`.
  - `nightfarer` is the `[Name]` tag from the text, or null.
  - `self_stacking` is the source's int (0/1/2), or null if unknown.
  - `rollable` is true for `reliquary.json` rows.
  - `source` is `"game"` or `"patch"`.
  - Effects are sorted by text, curses sorted.
- Patches shape:
  - `{"add": [{"text", "kind", "category", "evidence"}], "replace": [{"old", "new", "evidence"}]}`.
  - A `replace` keeps the old row's tags under the new text.
  - A patched row has `source: "patch"`.

- [ ] **Step 1: Write failing tests** in `tests/test_lexicon.py`, using small in-memory fixtures:
  - `test_rollable_rows_map_kind_and_curse`: rows Standard / Depth Of Night / Both map to standard / deep / both; a `Curse: "1"` row lands in `curses`, not `effects`.
  - `test_nightfarer_from_tag`: `"[Wylder] Character Skill inflicts Blood Loss"` → `nightfarer == "Wylder"`; an untagged text → None.
  - `test_text_not_in_effect_names_fails`: a reliquary text missing from `effect_names` → `ValueError`.
  - `test_fixed_only_effects_included`: a fixed-relic text in `effect_names` but not in `reliquary` is in `effects` with `rollable False`, `kind "standard"`, `self_stacking None`.
  - `test_fixed_text_unknown_fails`: a fixed text in neither the game names nor the patches → `ValueError`.
  - `test_patch_add_and_replace`: `add` gives a new row with `source "patch"`. `replace` removes `old`, adds `new` with old's kind and category, and has `source "patch"`.
  - `test_replace_unknown_old_fails`: `ValueError`.
  - `test_output_sorted_and_deterministic`: `build(...)` twice gives equal JSON dumps, and the effect texts are sorted.
  - `test_check_detects_stale`: `main(["--check", "--out", tmp])` against a tmp file with different content returns 1, and 0 when equal. Monkeypatch the fetch function.
- [ ] **Step 2: Run them to verify they fail.** Run `uv run -m unittest tests.test_lexicon -v`. Expected: ImportError or failures.
- [ ] **Step 3: Implement `scripts/build_lexicon.py`.**
  - `fetch(path) -> bytes` with `urllib.request` against the pinned base URL.
  - `build(...)` as specified.
  - `main(argv=None) -> int`: loads `reference/fixed-relics.json` and `reference/lexicon-patches.json`, then writes `json.dumps(lexicon, indent=1, ensure_ascii=False) + "\n"`, or compares it in `--check` mode.
  - Tests import it via `sys.path` insertion of `scripts/`, as `tests/test_scoring.py` does.
- [ ] **Step 4: Write `reference/lexicon-patches.json`.**
  - `add`: the Duchess "Reprise events…" text (kind `both`, category `Character-Specific`). Evidence: "17 relics in mfk-relicdb.json, read independently by scan_relics.py and gideon; not in the 2025-12-29 game export".
  - `replace`: old `[Executor] Character Skill Boosts Attack but Attacking Drains HP`, new `…but Lowers Damage Negation While Attacking`, with evidence "12 relics; the old text is on none".
- [ ] **Step 5: Run the tests to verify they pass.** Run `uv run -m unittest tests.test_lexicon -v`. Expected: all PASS.
- [ ] **Step 6: Generate and sanity-check the lexicon.**
  - Run `uv run scripts/build_lexicon.py`, then `uv run scripts/build_lexicon.py --check`. Expected: exit 0.
  - Then confirm with a one-liner: every effect text and curse in `/Users/mfk/dev/nightreign/mfk-relicdb.json` is in the lexicon. Expected: 0 missing.
  - Kind check: the Duchess add's kind is a guess, so look up a DB relic carrying it. Set `kind` to `standard` or `deep` if it's on only one relic kind.
- [ ] **Step 7: Run `uv run scripts/check_fixed_relics.py /Users/mfk/dev/nightreign/mfk-relicdb.json`.** Expected: exit 0. If the two wording fixes made it fail, it was relying on the old texts; fix the check to compare exact text.
- [ ] **Step 8: Commit.** `jj commit -m "feat(lexicon): canonical relic lexicon from game data"`

### Task 2: Scanner uses the lexicon

**Files:**
- Modify: `scripts/scan_relics.py`:
  - `Vocab` (lines 522-620): replace `from_db` and `add_fixed`, drop `unconfirmed` and `fits_pattern`.
  - `group_lines` (660-661) and `learn_vocab` (688-709): delete `learn_vocab`.
  - `hp_fp_from_icon` (724), `build_relic` (745-770), and `main` (933-985): add the `--lexicon` arg, change the `--prev` help text, and drop the learn step and its prints.
  - Module docstring step 3.
- Modify: `scripts/audit_scan.py:56-67`: `--lexicon` arg; `Vocab.from_lexicon`.
- Test: `tests/test_scan_vocab.py`. It skips the whole module if `cv2` can't be imported, so the stdlib `unittest discover` run stays green.

**Interfaces:**
- Consumes: `reference/lexicon.json` (Task 1 shape).
- Produces:
  - `Vocab.from_lexicon(lexicon: dict, fixed: list[dict]) -> Vocab`.
    - names = `GENERIC_NAMES` ∪ fixed names.
    - effects = the lexicon effect texts.
    - curses = the lexicon curses.
    - `name_attrs` = (color, kind) of each non-generic fixed name.
  - `Vocab.accepts` is removed; callers use `Vocab.knows`.
  - `DEFAULT_LEXICON = Path(__file__).resolve().parent.parent / "reference" / "lexicon.json"`.

- [ ] **Step 1: Write failing tests** in `tests/test_scan_vocab.py`. Build a tiny lexicon dict, construct `RawRelic`/line objects the way `read_panel` returns them (check the dataclasses near the top of `scan_relics.py`), and call `build_relic`:
  - `test_from_lexicon_contents`: generic names and the fixed names are in `names`, a fixed unique name is in `name_attrs`, and lexicon curses are in `curses`.
  - `test_known_text_snaps`: OCR `"Physical Attack Up +3"` → that text, with no flags.
  - `test_unknown_family_member_is_flagged`: the lexicon has `"Improved Attack Power with 3+ Spears Equipped"`; OCR reads `"Improved Attack Power with 3+ Great Katanas Equipped"`. The result keeps the raw text and has the flag `unverified_effect:…`, and `vocab.effects` is unchanged afterwards.
  - `test_hp_fp_switch_uses_lexicon`: the lexicon has only `"HP Restoration upon Bow Attacks"`; OCR reads `"FP Restoration upon Bow Attacks"` with a red icon (R−B = 0). The result is the HP text, with no flags.
  - `test_no_learn_vocab`: `not hasattr(scan_relics, "learn_vocab")`.
- [ ] **Step 2: Run them to verify they fail.**
  - Run `uv run --with opencv-python-headless --with numpy --with tesserocr --with rapidfuzz -m unittest tests.test_scan_vocab -v`.
  - Expected: `from_lexicon` AttributeError, and the flag test fails.
- [ ] **Step 3: Implement the changes listed under Files.**
  - In `build_relic.resolve`, delete the `fits_pattern` branch.
  - Delete the `unconfirmed` snap block (lines 764-770).
  - In `main`, load the lexicon with `json.loads(args.lexicon.read_text())`. Exit with a clear message if it's missing, naming `uv run scripts/build_lexicon.py`. Print `vocab: N names, N effects, N curses from <lexicon>`.
- [ ] **Step 4: Run Task 2's tests and Task 1's tests.** Expected: all PASS. Also run `uv run -m unittest discover -s tests`, where the scanner tests skip. Expected: OK.
- [ ] **Step 5: Commit.** `jj commit -m "feat(scan): snap to the canonical lexicon, stop learning vocabulary"`

### Task 3: Acceptance scans

**Files:** no code, unless a scan exposes a bug. Outputs go to the session scratchpad.

- [ ] **Step 1: Scan with no previous DB.**
  - Run `uv run scripts/scan_relics.py /Users/mfk/dev/nightreign/mfk-relic-v2.mp4 --prev /nonexistent.json -o $SCRATCH/lex-noprev.json --debug-dir $SCRATCH/crops`.
  - Count the relics whose (kind, name, sorted effects+curses) match `mfk-relicdb.json`.
  - Expected: ≥ 1,829 of 1,855 match, and every non-matching relic is flagged. Otherwise, view each non-matching unflagged relic's crop and record whether the DB or the scan is wrong.
- [ ] **Step 2: Scan with the previous DB (default `--prev`).**
  - Expected: matches ≥ 1,829, and IDs are reused for ≥ 1,847 relics, as in today's run.
- [ ] **Step 3: Check the Executor text by eye.** Open the crop of one relic carrying `[Executor] Character Skill Boosts Attack but Lowers Damage Negation While Attacking` and confirm the game shows that wording. Update the patch evidence to "confirmed by eye, crop at <t>s of mfk-relic-v2.mp4".
- [ ] **Step 4: If anything changed, commit.** `jj commit -m "fix(scan): ..."`

### Task 4: Docs

**Files:**
- Modify: `CLAUDE.md`, data section:
  - Add a lexicon bullet: what it is, its source and pin, regenerating with `uv run scripts/build_lexicon.py`, `--check`, and the patch file with an evidence requirement.
  - Reword the scanner bullet: it snaps to the lexicon, and `--prev` is only for IDs and garbled-text repair.
  - Reword the `fixed-relics.json` line: names, colors and checks.
- Modify: `CLAUDE_TODO.md`: add "Use `reference/lexicon.json` `self_stacking` and the source's `EffectExtendedDescription` numbers to settle the (unverified) stacking and size rules in CLAUDE.md."

- [ ] **Step 1: Edit both files.**
- [ ] **Step 2: Run `uv run -m unittest discover -s tests`.** Expected: OK.
- [ ] **Step 3: Commit.** `jj commit -m "docs: canonical lexicon"`
