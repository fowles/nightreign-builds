# Scoring Engine Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the eleven per-build scoring scripts with one engine plus a Python config per build, and use it to live-score loadouts in the workshop.

**Architecture:** `scripts/scoring/` holds the engine (relic parse, effect model, slice damage, eHP sustain, curse/Dormant penalties, ailment model, search, CLI). `scripts/configs/<name>.py` holds one `Build` subclass per current script with its tables and hooks. Old script files become thin wrappers. Legacy code stays importable until its parity check passes, then is deleted.

**Tech Stack:** Python ≥3.12 stdlib only, run with `uv run`; `unittest`; vanilla JS front end.

**Spec:** `docs/superpowers/specs/2026-11-28-scoring-engine-design.md`

## Global Constraints

- No weight, coverage, curse penalty or fight-model value changes. Pure refactor.
- Every loadout in the committed `builds/*.json` re-scores to its stored `score` split ±0.01 (golden test).
- Per config, 300 random legal loadouts score the same under legacy and new code ±1e-6 (parity test).
- Search parity: top score per (build, variant, vessel) unchanged ±0.01; equal-score different relics are listed, not blocking; any score change is reported to the user before it's accepted.
- No mutable module globals in `scoring/` or `configs/`: two configs (or two variants of one) must coexist in one process.
- Writeup commands keep working: `uv run scripts/<old name>.py <old flags>`.
- Always `uv run`; never `python`/`python3`. jj, not git: `jj commit -m` after each task; never push.
- Known quirks are preserved and logged to `CLAUDE_TODO.md`, not fixed.

## Review Focus

1. **Two configs in one server process.** Scoring Raider then Ironeye then Raider again must give identical numbers (no shared state). Test in Task 1 (`test_configs_isolated`) and Task 8.
2. **Loadouts with empty slots or relics missing from the DB** (sold relics, blank builds). `breakdown` takes only present relics; the server skips null ids and reports unknown ids. Test in Task 8.
3. **Off-color or wrong-kind relic in a slot** (the picker allows it with a confirm). Scoring ignores slot colors; the server returns a `misfit` list. Test in Task 8.
4. **The same relic twice in a loadout** (the Wylder White-slot quirk, or a hand edit). Scored as two copies, as legacy does; the server lists it under `duplicates`. Test in Task 8.
5. **A build file run with no `scorer`** (written before this work). The golden test and the server derive it from `runs[].script` and `args` through `scoring.cli.scorer_from_run`. Test in Task 2.

---

### Task 1: Engine core + `raider_charged` config

**Files:**
- Create: `scripts/scoring/__init__.py`, `model.py`, `relics.py`, `damage.py`, `sustain.py`, `engine.py`
- Create: `scripts/configs/__init__.py`, `scripts/configs/raider_charged.py`
- Create: `tests/legacy_score.py`, `tests/test_scoring.py`

**Interfaces:**
- Produces:
  - `scoring.model`: `POINTS_PER_PCT = 0.4`; `class Pct(float)` with `.kind` ∈ {damage, maxhp, heal, negation, fp}, `.scope`, `.size`, float value = ranking weight; `family(text) -> (str, int)`.
  - `scoring.relics`: `class Relic` (`id, name, color` one letter, `kind, effects, parsed: list[(family, tier)], dormant: list[str], curses: list[str], unverified: list[str], start: list[str]`, `fits(slot) -> bool`); `load_relics(db=DB) -> list[Relic]` (cached by DB mtime).
  - `scoring.damage`: `damage_points(buffs: list[Pct], slices: list[tuple[float, frozenset]]) -> float`; `coverage_slices(coverage: dict) -> list[tuple[float, frozenset]]`: one slice per non-"all" scope plus a remainder slice with no tags.
  - `scoring.sustain`: `sustain_points(effects, incoming, affinity, budget, maxhp_extra=(), bars_extra=0.0) -> float` with the `"all"` negation scope.
  - `scoring.engine.Build`: class attributes = the tables named in the spec; methods `pct/ehp/negation/heal/team/fp(...)` (effect constructors using `self` fight model), `weights(fam, tier) -> list[(category, value)]`, `breakdown(relics, report=None) -> dict[str, float]` (keys damage, sustain, utility, penalties), `score(relics) -> float`, `solo(relic) -> float` (cached per instance), `requirements() -> dict[str, Callable[[list[Relic]], bool]]`, `broken(relics) -> list[str]`, `scorer() -> {"config": str, "params": dict}`. Hooks with no-op defaults: `slices(ctx)`, `hook_effects(ctx)`, `curse_penalty_for(curse, n, ctx) -> float`, `dormant_penalty(dormant: list[str]) -> float`, `rank_weight(kind, scope, size, points) -> float`.
  - `scoring.engine.Ctx`: `relics, tiers: dict[family, best tier], curses: Counter, dormant: list, starts: list, pcts: list[Pct], slices, parts, report, bars_lost: float, maxhp_curse: list[float]`.
  - `scoring.get(name, **params) -> Build`; `scoring.CONFIGS: dict[str, type[Build]]`.
  - `tests/legacy_score.py`: `uv run tests/legacy_score.py <script> [args...]` reads `{"loadouts": [[ids...]]}` on stdin and prints `[{damage, sustain, utility, penalties}]`, setting up the legacy module exactly as its `main()` does before searching. One setup function per legacy script; run in a subprocess per script because legacy modules patch shared globals.

- [ ] **Step 1: Write the failing tests** in `tests/test_scoring.py`:
  - `test_coverage_slices_match_rc_formula`: for `raider_charged.COVERAGE` and a few hand-built buff lists, `damage_points(buffs, coverage_slices(cov))` equals the legacy rc formula ±1e-9.
  - `test_parity_raider_charged`: 300 random loadouts (seeded `random.Random(0)`, 3 standard + 3 deep active relics, any colors) scored by `scoring.get("raider_charged")` and by `legacy_score.py raider_charged` agree ±1e-6 per part.
  - `test_configs_isolated`: score one loadout with `get("raider_charged")`, construct a second instance with a modified table, score again with the first: unchanged.
- [ ] **Step 2: Run** `uv run -m unittest tests.test_scoring -v`. Expected: FAIL (`No module named scoring`).
- [ ] **Step 3: Implement** the modules above and `configs/raider_charged.py` (tables copied verbatim from `scripts/raider_charged.py`). `breakdown` keeps legacy semantics exactly: stacking families count every copy; negative values always apply; other families keep the best value per (family, category); best-value comparison starts at 0. Curses not in the table cost `curse_default = -2`.
- [ ] **Step 4: Run** the tests. Expected: PASS.
- [ ] **Step 5: Commit** `jj commit -m "feat(scoring): engine core and raider_charged config"`.

### Task 2: Search, CLI, build-file `scorer`, golden test

**Files:**
- Create: `scripts/scoring/search.py`, `scripts/scoring/cli.py`
- Modify: `scripts/buildfile.py` (add `scorer` to each run), `scripts/raider_charged.py` (becomes `from scoring.cli import run; run("raider_charged")`, keeping its docstring), `scripts/regen_builds.py` (add `--out DIR`)
- Create: `scripts/compare_builds.py`
- Test: `tests/test_scoring.py`

**Interfaces:**
- Consumes: Task 1.
- Produces:
  - `scoring.search.SearchOpts` dataclass: `per_slot=80, keep=2000, max_curses=99, curse_scope="all"|"deep", fixed_normal: list[Relic]|None, lock: list[Relic] (locked into whichever side they fit), always: Callable[[Relic], bool]|None, bucket: Callable[[tuple], Hashable]|None, require_normal/require_deep/require_all: list[Callable], context: list[Relic] (score triples together with these)`.
  - `search(build, relics, normal, deep, opts) -> list[tuple[float, tuple[Relic, ...], tuple[Relic, ...]]]`, sorted by score desc, then by relic ids (stable tie-break).
  - `scoring.cli.run(config_name, argv=None)`: shared flags `--top --vessel --per-slot --keep --max-curses` + `buildfile.add_args` + `Build.add_args(ap)`; `Build.from_args(args) -> Build`; `Build.search_opts(args, relics) -> SearchOpts`. Prints the legacy per-vessel `describe` blocks and summary.
  - `scoring.cli.scorer_from_run(run: dict) -> {"config", "params"}`: maps `runs[].script` (legacy name) and `args` to a config through `from_args`.
  - Build file runs gain `"scorer": build.scorer()`.
  - `regen_builds.py --out DIR` writes there instead of `builds/`. `compare_builds.py A B` prints, per (build, variant, vessel), `same`, `tie (different relics, equal score)` or `CHANGED old → new`, and exits 1 on any CHANGED.

- [ ] **Step 1: Write the failing tests:**
  - `test_golden_scores`: for every `builds/*.json` loadout whose run maps to a migrated config (skip others for now, listing them), `get(**scorer).breakdown(relics)` matches the stored split ±0.01. Uses `scorer_from_run` when a run has no `scorer`.
  - `test_scorer_from_run_legacy`: a run `{"script": "scripts/ironeye.py", "args": ["--build", "isa", "--min-isa", "4"]}` maps to config `ironeye` with `build="isa"`, `min_isa=4` once Task 6 lands; until then, `raider_charged` with `[]` maps to `{"config": "raider_charged", "params": {}}`.
  - `test_search_stable_ties`: two runs of `search` on the same input return identical id lists.
- [ ] **Step 2: Run** `uv run -m unittest tests.test_scoring -v`. Expected: FAIL.
- [ ] **Step 3: Implement.** Search mirrors legacy `top_triples` + cross: shortlist `per_slot` per slot by `solo`, plus `always` relics; keep the best `keep` triples split evenly across buckets (default bucket = has rally); cross normal × deep; apply curse cap and requirements.
- [ ] **Step 4: Run** the tests. Then `uv run scripts/regen_builds.py --out /tmp-dir raider-charged-sustain` (use the session scratchpad) and `uv run scripts/compare_builds.py builds <dir>`. Expected: tests PASS; compare shows no CHANGED.
- [ ] **Step 5: Commit** `jj commit -m "feat(scoring): shared search and CLI; raider_charged runs on the engine"`.

### Task 3: Raider-family configs (duchess, wylder, fists, undertaker)

**Files:**
- Create: `scripts/configs/duchess_twinblade.py`, `wylder_skill.py`, `raider_fists.py`, `undertaker_successive.py`
- Modify: the four scripts → thin wrappers; `tests/legacy_score.py` (setup for each)
- Test: `tests/test_scoring.py` (`test_parity_<config>` for each, with variants: duchess `twinblade` share; wylder `skill_share`, `bleed`; undertaker every `weapon`)

**Interfaces:** Consumes Tasks 1–2. Config specifics:
- duchess: param `twinblade: float`; requirements `rally`, `need_str` (when set).
- wylder: params `skill_share`, `bleed`, `no_rally`, `need_bleed`; `fixed_normal` = `BASE_IDS` seated by color (shared helper `scoring.search.seat(relics, colors)`); `curse_scope="deep"`.
- fists: `dormant_penalty` refunds duplicate Fists Dormant Powers; bucket = (rally, has Fists Dormant); requirement `fists_dormant`.
- undertaker: param `weapon` ∈ WEAPONS, `necklace: bool`; `lock=[R01931]` when necklace; `hook_effects` adds `STAT_COST` when the Dex swap is present; requirements `rally`, `own_dormant` (drop variants), `dex_swap` (curved); `REQUIRE_BONUS` replaced by `always` = relics meeting a requirement.

- [ ] **Step 1:** Write the four parity tests. **Step 2:** run, expect FAIL. **Step 3:** implement configs + wrappers. **Step 4:** run tests (PASS); regen these builds to the scratchpad and compare (no CHANGED; list ties). **Step 5:** `jj commit -m "feat(scoring): duchess, wylder, fists, undertaker configs"`.

### Task 4: Guardian configs (sustain, poke)

**Files:** Create `scripts/configs/guardian_sustain.py`, `guardian_poke.py`; wrappers; legacy setup; parity tests (poke with `initial` param and `min_isa`).

**Interfaces:** poke subclasses sustain's config; `fixed_normal` from `--base`; requirement `min_isa`. Preserve the stale-coverage ranking quirk by computing `rank_weight` from the default `initial` share, not the param.

- [ ] Steps as Task 3. Commit `jj commit -m "feat(scoring): guardian configs"`.

### Task 5: Ailment configs (executor, dregs)

**Files:**
- Create: `scripts/scoring/ailments.py`, `scripts/configs/executor_sleep.py`, `raider_dregs.py`; wrappers; legacy setup; parity tests (executor `min_engine` 1/3/4; dregs default, `no_engine`, `min_rally 2`).

**Interfaces:**
- `scoring.ailments.AilmentModel` dataclass with every constant both scripts use (hits taken, uptime, base resist, resist down, floor or None, proc cycles, natural buildup or 0, ON_HIT, BELOW_MAX, PROC_COST, RESIST_FAMILY, RESIST_SIZES); `procs(curses, tiers) -> (dict[ailment, procs], natural)`; `uptime(procs, seconds) -> float`. Executor and Dregs pass their own values; the divergent formulas become fields, not branches on build name.
- Configs use `hook_effects(ctx)` for Tenacity, Sleep-in-Vicinity, gauge, regen, proc cost (`ctx.bars_lost`), sleep-proc cost, Dregs ramp, rot heal; `dup_curse_exempt`; dregs `lock=[Dregs]`, `context=[Dregs]` and solo re-rank next to Dregs; `exclude` ids.

- [ ] Steps as Task 3. Commit `jj commit -m "feat(scoring): shared ailment model; executor and dregs configs"`.

### Task 6: Slice configs (ironeye, revenant)

**Files:** Create `scripts/configs/ironeye.py`, `revenant_incant.py`; wrappers; legacy setup; parity tests (ironeye each `build`, `switch_add`; revenant each `build`, `rally`).

**Interfaces:** both override `slices(ctx)` (Ironeye from build profile and starting element; Revenant from spell mix); `rank_weight` uses the fixed 0.5 coverage proxy; families in two categories through `weights()`; `curse_penalty_for` adds `ARD_AMPLIFY` and the poison-build UA override; revenant adds Pct kind `fp` (scored as marginal damage, reported under utility) and converter rules; bucket = (rally, min(2, focus)); requirements `min_isa`, `art_poison`, `night_of_the_lord`, `min_focus`, `converter`. `revenant_incant.py --inventory` keeps working.

- [ ] Steps as Task 3. Commit `jj commit -m "feat(scoring): ironeye and revenant configs"`.

### Task 7: Retire legacy code, full regen

**Files:** Remove legacy engine code from the wrapper scripts (kept only as wrappers); delete `tests/legacy_score.py` and the parity tests; modify `CLAUDE.md` (scoring section: engine + configs, how to add a build), `CLAUDE_TODO.md` (the three known quirks).

- [ ] **Step 1:** Full `uv run scripts/regen_builds.py --out <scratchpad>` (~15 min, background) and `compare_builds.py`. Expected: no CHANGED. List ties.
- [ ] **Step 2:** Copy regenerated files into `builds/` (they now carry `scorer`). Run `uv run -m unittest discover -s tests`. Expected: PASS, golden test covers every build file with none skipped.
- [ ] **Step 3:** Commit `jj commit -m "refactor(scoring): retire legacy engines; build files record their scorer"`.

### Task 8: Live scoring in the workshop

**Files:**
- Modify: `scripts/workshop/server.py`, `scripts/workshop/data.py` (saved builds store `scorer`), `scripts/workshop/static/app.js`, `style.css`
- Test: `tests/test_workshop.py`

**Interfaces:**
- `POST /api/score` `{scorer, loadout}` → `{damage, sustain, utility, penalties, total, report, rally: bool, broken: [str], unknown: [id], misfit: [id], duplicates: [id]}`.
- `POST /api/score/candidates` `{scorer, loadout, slot: {side, i}, ids: [id]}` → `{base: total, deltas: {id: Δtotal}}`.
- `GET /api/scorers?nightfarer=X` → distinct `scorer` values from build files, each with a label `"<build> · <variant>"`.
- Server keeps one `Build` per distinct scorer (cache keyed by JSON of scorer).

- [ ] **Step 1: Write failing tests:** `test_score_matches_build_file` (POST a build file's loadout with its scorer → total equals stored ±0.01); `test_score_handles_empty_and_unknown` (null slots and `R99999` → 200, `unknown == ["R99999"]`); `test_score_reports_misfit_and_duplicates`; `test_candidates_delta` (delta for the relic already in the slot is 0); `test_scorers_for_nightfarer`; `test_two_scorers_interleaved` (Raider, Ironeye, Raider → same Raider total).
- [ ] **Step 2:** run, expect FAIL. **Step 3:** implement server, then UI: editor shows live split next to the stored score, broken requirements as warnings; picker requests deltas for the visible candidates (debounced) and offers "score change" sort (default when a scorer exists); blank builds get a scorer picker from `/api/scorers`; saved builds store `scorer`. **Step 4:** tests PASS; verify in the browser pane (swap a relic, see the total change; drop Undertaker curved's Dormant Power, see the warning). **Step 5:** `jj commit -m "feat(workshop): live scoring with per-candidate score change"`.
