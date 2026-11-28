# Scoring engine + per-build configs

Date: 2026-11-28. Status: draft for approval.

## Why

The workshop (`scripts/serve.py`) lets you swap relics in a loadout, but it can't re-score the edit: each build's score lives in its own script, and those scripts are copies of each other with drift. The goal is **one scoring library** that every build uses, so:

- the workshop can score any loadout for any build, live, with the same numbers the scripts produce;
- fixes to shared logic (sustain, curses, Dormant Powers, search) land once;
- a new build is a config, not a 500-line copy.

You asked for shared libraries rather than per-script adapters.

## Goals

1. `scoring.get(config, **params).breakdown(relics)` returns the four-part score (damage / sustain / utility / penalties) and an optional report, for every existing build and variant.
2. **Scores don't change.** Every loadout in today's `builds/*.json` re-scores to its stored numbers (±0.01). This is the refactor's acceptance test.
3. **Search results don't change** without your sign-off: re-running every `regen_builds.py` run produces the same top loadout per vessel. *Same* means the same top score (±0.01). A different set of relics with an equal score is a tie broken differently: it gets listed in the phase report but needs no sign-off. A lower or higher top score is a real difference and gets reported with its cause before it's accepted. *(My call: the unified search uses one stable tie-break rule instead of copying each script's sort order.)*
4. Build files record which config and params scored them, so the server knows how to re-score a loadout (including a saved one, through `based_on`).
5. The workshop shows the live score split for the edited loadout and the score change for each candidate in the picker, and can sort candidates by it.
6. The command lines in the writeups keep working (`uv run scripts/ironeye.py --build isa --min-isa 4`, etc.).

## Non-goals

- Changing any weight, coverage share, curse penalty or fight-model guess. Pure refactor.
- Fixing the scoring quirks the survey found (see "Known quirks"). They're preserved so goal 2 holds, and logged in `CLAUDE_TODO.md`.
- Making configs pure data (TOML/JSON). Several builds need real code (below).
- Running searches from the workshop. Searches stay on the command line (`regen_builds.py`); the server only scores.

## Anti-goals

- A refactor that "mostly" matches. If a number moves, the refactor is wrong until explained.
- A plugin framework. Hooks exist only where a current build needs one.

## What exists today

Eleven scripts, four engine lineages (from the survey):

| Lineage | Scripts | Damage model |
|---|---|---|
| `raider_charged.py` (rc) and scripts that monkeypatch it | raider_charged, duchess_twinblade, wylder_skill, raider_fists, undertaker_successive | disjoint coverage scopes |
| older rc copy | guardian_sustain, guardian_poke | same, no `"all"` negation scope |
| rc copy + ailment/proc engine | executor_sleep, raider_dregs | same + ailment engine (two divergent copies) |
| tagged-slice engine | ironeye, revenant_incant | overlapping tagged slices; `Model` object |

Builds need these engine features: four Pct kinds plus "fp"; families that score in two categories; tier-indexed weights; build-level computed effects (ailment procs, Tenacity uptime, Dregs ramp, poison uptime and Marking rate, switch-affinity slices, flat damage); conditional modifiers (stat cost when a family is present, starting-armament affinity conflicts, converter conflicts, Dormant duplicate refund, build-dependent curse penalties, `ARD_AMPLIFY`, DUP_CURSE exemptions); search with requirements, locked relics, fixed normal sides, always-candidate relics, bucketed shortlists, context-aware triple scoring, global or deep-only curse caps.

## Approaches considered

- **A. Engine library + a Python config per build (chosen).** Shared engine does everything data can express; each config is a small class with its tables and only the hooks it needs. Handles the poison model, Dregs ramp and converters without a DSL.
- **B. Score-only library.** Share `score()`/`breakdown()`, leave each script's search and `main`. Less churn, but most duplication (search, CLI, describe, `--json`) stays, and five more copies of search drift.
- **C. Pure-data configs.** Rejected: the build-specific logic is code.

You picked A.

## Design

### Layout

```
scripts/scoring/
  __init__.py      get(name, **params) -> Build; CONFIGS registry
  model.py         Pct, effect constructors (pct, ehp, negation, heal, team, fp), family()
  relics.py        Relic (build-independent parse of the DB), load_relics()
  engine.py        Build base class: tables + breakdown() pipeline + hook points
  damage.py        slice-based damage_points; coverage -> slices
  sustain.py       eHP product (with "all" scope)
  ailments.py      shared ailment/proc model, parameterized for Executor and Dregs
  search.py        two-side cross search with requirements, locks, buckets
  cli.py           shared argparse/main/describe/--json for every config
scripts/configs/
  raider_charged.py, duchess_twinblade.py, ... one module per current script
scripts/<old name>.py   thin entry points: run(<config>) so writeup commands still work
```

### Relic

Parsed once per process from the DB, independent of any build: id, name, color, kind, effects, `parsed` (family, tier) per non-Dormant effect, `dormant`, `curses`, `unverified`, `start` (starting-armament affinities). Build-dependent values (solo score, engine flags, "key" relic) live in a per-build cache, not on the Relic, so one server process can score many builds.

### Damage: one model

Damage is always `Σ slice.share × Π(1 + buff) over buffs whose scope is "all" or in slice.tags`, as in ironeye. The coverage model is a special case: one slice per narrow scope `s` (share `COVERAGE[s]`, tags `{s}`) plus a remainder slice (share `1 − Σc`, no tags). This is algebraically identical to rc's formula, so the two lineages merge. A config supplies either `coverage` (a dict) or overrides `slices(ctx)`.

### Sustain

One eHP product with the `"all"` negation scope (rc's version). Guardian/Executor/Ironeye never use `"all"`, so they score the same.

### Build (config) class

Class attributes are the tables: `nightfarer`, `coverage`, `incoming`, `fight_hp_budget`, `ally_factor`, `allies`, `categories` (category → family → tier weights; a family may appear in two categories), `stacking`, `prefix_weights`, `dormant_ok`, `dormant_bad`, `dormant_extra`, `curse_penalty`, `curse_default`, `dup_curse`, `dup_curse_exempt`, `curse_maxhp`, `unverified`, `vessels`, `rally`. Variant params (`--weapon`, `--build`, `--twinblade`, ...) are `__init__` arguments that rebuild the tables; no module globals are mutated, so builds can coexist in one process.

`breakdown(relics, report=None)` runs one pipeline:

1. Collect effects: stacking families count every copy; negatives always apply; other families keep the best value per (family, category).
2. `hook_effects(ctx)`: the config adds Pcts, flat points, slices or penalties computed from the whole loadout (poison model, Dregs ramp, ailment procs, Marking, switch-affinity slices, stat costs, converter rules). `ctx` exposes best tiers, curse counts, Dormant list, starting affinities, the Pct list and the report dict.
3. Damage from slices; sustain from the eHP product; curse max-HP inside the product, reported as penalty.
4. Curses: `curse_penalty_for(curse, n, ctx)` (default table lookup + `dup_curse`), so Ironeye's poison-build override and `ARD_AMPLIFY` are hooks, not engine code.
5. Dormant Powers: `dormant_penalty(list)` (default table + `dormant_extra`), overridable for the Fists refund.
6. Unverified flags.

Each config also provides `rank_weight(effect)`: the per-relic ranking value used to shortlist relics in search (rc uses coverage-scaled points, ironeye a fixed 0.5 coverage). Kept per config so search shortlists, and therefore search results, don't change.

### Search

One `search(build, relics, vessel, opts)` covering every current mode: `per_slot`, `keep`, `max_curses` (whole loadout or deep side), fixed normal side (Wylder, Guardian poke), relic locked into a side (Glass Necklace, Dregs), always-candidate predicate, bucket key (rally × fists, rally × focus, ISA share), side and whole-loadout requirement predicates, and context-aware triple scoring (score triples next to the locked relic). Configs declare their search options; CLI flags (`--min-isa`, `--need-str`, ...) map onto them in the config.

**Requirements live on the config, not just in search.** Each config exposes `requirements(params)`: named predicates over a six-relic loadout (rally for melee, Undertaker's own-weapon Dormant Power, `--need-str`, `--min-isa`, `--min-focus`, `--min-engine`, `--min-rally`, the required converter or locked relic). Search uses them as filters; the server reports which ones a loadout breaks, so dropping the curved-sword Dormant Power in the workshop shows a warning instead of just a higher score. Search-only flags that are requirements are recorded in `scorer.params` too, so the server checks the same rules the run used. *(My call.)*

Undertaker's `REQUIRE_BONUS` solo-score hack becomes a proper "always candidate + requirement". If that changes any Undertaker search result, I'll report it (goal 3).

### CLI and build files

`scoring.cli.run(config_name)` provides the shared flags (`--top`, `--vessel`, `--per-slot`, `--keep`, `--max-curses`, `--json*`) plus the config's own, prints the same per-vessel output and summary as today, and writes build files. Each run in a build file gains:

```json
"scorer": {"config": "ironeye", "params": {"build": "isa", "switch_add": 4}}
```

`regen_builds.py` keeps its RUNS table and still calls the old script names.

### Server

- `POST /api/score` `{scorer, loadout}` → `{damage, sustain, utility, penalties, total, report, rally, broken: [requirement names]}`.
- `POST /api/score/candidates` `{scorer, loadout, slot, ids}` → score delta per candidate id, computed server-side with the config's cached relic data.
- The editor shows the live split next to the stored script score and highlights the change. The picker gets a "score change" column and sorts by it by default once scored.
- Saved builds store their `scorer` (copied from the loadout they came from). New blank builds pick a scorer from the distinct `scorer` values already in `builds/*.json` for that Nightfarer, labeled by build and variant. No params form; a new param set comes from a new run. *(My call.)*
- `scorer.params` records every scoring param with defaults filled in, plus the requirement flags; not pure search knobs like `--per-slot` or `--keep`.

## Verification

1. **Golden scores (fast, unit test):** re-score every loadout in `builds/*.json` with its `scorer`; must match the stored score split ±0.01.
2. **Old vs new on random loadouts (during migration):** for each config, 300 random legal six-relic loadouts scored by the old script module and the new config must match ±1e-6. Old scripts are deleted only after this passes.
3. **Search parity (slow, run per phase):** `regen_builds.py` into a temp dir; diff top loadouts per vessel against committed build files.

## Migration order

1. Engine core + golden test + `raider_charged` config.
2. rc family: duchess, wylder, fists, undertaker; Guardian sustain and poke.
3. Ailment builds: executor_sleep, raider_dregs (shared `ailments.py`).
4. Slice builds: ironeye, revenant_incant.
5. Server scoring endpoints and UI.

One commit per phase. Each phase passes checks 1-3 for the configs it touches. Old modules stay until every script that imports or monkeypatches them has migrated (rc-family scripts patch `raider_charged`, `revenant_incant` imports `ironeye`, `guardian_poke` imports `guardian_sustain`).

## Known quirks (preserved, logged to CLAUDE_TODO.md)

- `wylder_skill.py` can seat the same relic twice when a deep slot is White.
- `guardian_poke.py --initial` updates coverage after the weights were built, so relic ranking uses the stale share.
- Revenant's `fp()` hardcodes 0.4 instead of `POINTS_PER_PCT` (same value today).

## Left to the builder

- Exact names of hooks and helper functions.
- How describe() output is formatted, as long as it carries the same information.
- Whether `scripts/configs/` modules are one class each or share small helpers (e.g. Duchess and Wylder both filter rc's sustain table).
