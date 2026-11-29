# CLAUDE_TODO

- `characters/wylder.md:95` lists `Repeated Evasions Lower Damage Negation` as Costly, but CLAUDE.md says it is fine (only chained dodges trigger it). `scripts/wylder_skill.py` follows CLAUDE.md.
- Scoring quirks kept on purpose when the scripts moved to the shared engine (scores had to match exactly):
  - `scripts/configs/guardian_poke.py`: `--initial` changes the damage share after the weights are built, so relic ranking for search uses the default share (0.5). Scores use the param.
  - `scripts/configs/revenant_incant.py`: `fp()` hardcodes 0.4 instead of `POINTS_PER_PCT` (same value today).
  - The old `wylder_skill.py` search could seat one relic in two slots when a deep slot is White. The shared search rejects repeats, so that quirk is gone; no Wylder vessel that holds the base set has a White deep slot, so no result changed.
- `reference/lexicon.json` carries the game's `self_stacking` value per effect (0/1/2, meaning unconfirmed), and the source's `Data/reliquary.json` has `EffectExtendedDescription` with real effect numbers. Both could settle the **(unverified)** stacking and size rules in CLAUDE.md.
