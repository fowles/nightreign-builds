# Executor: Sleep Engine

> Generated 2026-10-31 with `scripts/executor_sleep.py --min-engine 3`, re-run several times through 2026-11-29 (new relic DB with R02046, defensive stacking, the shared curse table, Tenacity softening other buildup curses). **2026-11-29: the build now requires 4+ engine curses and 3 Sleep curses** (`--min-engine 4 --min-sleep 3`, the new defaults). The old 3-engine top pick (Executor's Chalice, 102.1) and every 2 Sleep + 2 ARD pick no longer qualify; the best is now the **Executor's Goblet at 92.9**. Character reference: [characters/executor.md](../characters/executor.md).

**Goal:** a curse build that *wants* to fall asleep. Each Sleep proc triggers Tenacity right away (+20% attack and +8 stamina/s for 20 s, wiki.gg). `[Executor] Slowly Restore HP upon Ability Activation` then adds a stacking regen on every trigger: (0.27% max HP + 3) per second for 30 s (wiki.gg). `Taking Damage Causes Sleep Buildup` (+40 sleep per hit taken) and `All Resistances Down` (−80 to every resistance) are the fuel. The more copies you carry, the more procs you get.

**Requirements you set (enforced by the search):**
- the `[Executor] Slowly Restore HP upon Ability Activation` effect
- 4+ engine curses (Sleep + All Resistances Down) via `--min-engine 4`
- 3+ `Taking Damage Causes Sleep Buildup` via `--min-sleep 3`: you prefer 3 Sleep + 1 ARD over 2 Sleep + 2 ARD
- caution with other `Taking Damage Causes X` curses. The model makes them cost HP on every proc, and each All Resistances Down makes them proc more.

**Why the Sleep preference is a floor, not a weight.** The model scores the two mixes as the same engine: both reach the cap of 10 triggers per fight (`MAX_TRIGGERS`), so without the floor the search picks 2 + 2 on every vessel for the other effects on the relics that carry the curses (1.7–16.6 points, table below). A bonus big enough to flip that would distort the shared points scale. In play, Sleep is the fuel; ARD only lowers the bar and also lets enemy ailments land more often.

## Inventory ceiling: exactly 4 engine curses, 3 Sleep + 1 ARD

- **4 engine curses is the maximum, and every qualifying loadout carries R02046.** Engine curses only appear on deep relics. You own 93 Sleep/ARD relics (45 Sleep curses, 49 ARD curses). 92 carry exactly one; **R02046** (deep green) carries two (ARD and Sleep on different effects) plus the regen. Three deep slots give at most 2 + 1 + 1 = 4.
- So every loadout here is R02046 plus two deep Sleep-curse relics: 3 Sleep + 1 ARD. R02046 needs a green or white deep slot, which rules out the Executor's Urn, the Soot-Covered and Decrepit vessels, and the Erdtree, Giant's Cradle and Scadutree Grails.

## Results

Best 3 Sleep + 1 ARD loadout per vessel (`--min-engine 4 --min-sleep 3`):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Executor's Goblet | 92.9 | 21.8 | 83.6 | 0.0 | −12.5 |
| Forgotten Executor's Goblet | 91.0 | 13.7 | 86.8 | 0.0 | −9.5 |
| Sealed Executor's Urn | 88.3 | 13.7 | 81.5 | 5.0 | −12.0 |
| Executor's Chalice | 78.5 | 4.8 | 82.8 | 0.0 | −9.0 |
| Spirit Shelter Grail | 62.6 | 19.8 | 54.7 | 6.0 | −17.9 |

For comparison, the best 4-engine loadout with any mix (`uv run scripts/executor_sleep.py --min-sleep 1`; not in the build file, so the workshop doesn't list it) is 2 Sleep + 2 ARD on every vessel:

| Vessel | 2 Sleep + 2 ARD | 3 Sleep + 1 ARD | Gap |
|---|---|---|---|
| Forgotten Executor's Goblet | 96.6 | 91.0 | 5.6 |
| Executor's Chalice | 95.1 | 78.5 | 16.6 |
| Executor's Goblet | 94.6 | 92.9 | 1.7 |
| Sealed Executor's Urn | 93.0 | 88.3 | 4.7 |
| Spirit Shelter Grail | 72.8 | 62.6 | 10.2 |

The gaps come from the relics, not the engine: the 2 + 2 picks put ARD on rally or negation relics (R00462, R01191) that the 3-Sleep picks can't use. The Chalice loses most because its Sleep-curse deep relics in yellow are filler (R00206, R00503) and rally has to move to a normal slot. The Executor's Goblet loses least, so it moves from third to first.

Utility, poise, the per-sleep cost and the respec relic are hand-weighted.

## Best: Executor's Goblet (Normal R B G / Deep R B G)

**Score 92.9:** damage 21.8, sustain 83.6, utility 0.0, penalties −12.5. Unlock: Small Jar Bazaar, 1200 Murk. Slot colors from the game's chalice table (`reference/vessels.json`).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00880** Grand Burning Scene | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(out of focus)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Deep R | **R01478** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Improved Lightning Damage Negation +2 *(curse: Reduced Strength and Intelligence)*; Improved Blood Loss Resistance +1 |
| Deep B | **R01945** Deep Polished Drizzly Scene | **Sleep in Vicinity Improves Attack Power +1** *(curse: Reduced Intelligence and Dexterity)*; Improved Holy Damage Negation +2 *(curse: **Taking Damage Causes Sleep Buildup**)* |
| Deep G | **R02046** Deep Grand Tranquil Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing scarlet rot-afflicted enemy +1 *(out of focus; curse: **All Resistances Down**)*; Fire Attack Power Up +4 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |

- **Engine:** 3 Sleep + 1 ARD = 4. Sleep resistance 300 → 220 (guess) against 120 buildup per hit: a proc every ~1.8 hits, so sleeps hit the cap of 10 per fight. Tenacity uptime ~74% (+11.9% damage over a curse-free Executor), regen ~1.56 max-HP bars per fight, HP lost to non-sleep procs ~0.03 bars (one ARD lets fewer enemy ailments land than two).
- **Curses: 6.**
  - Sleep ×3 and ARD ×1: the engine.
  - Reduced Intelligence and Dexterity: −3. Dex is an S stat.
  - Reduced Strength and Intelligence: near-free (Str C).
  - No other `Taking Damage Causes X` curses, no `Reduced Damage Negation After Evading`, no Death, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** yes (R01478 +1).
- **Damage:** Sleep in Vicinity +1 (+20% on any nearby sleep, ~74% uptime), Night Invader and Tenacity give it the most damage of the top three.

## Alternative: Forgotten Executor's Goblet (Normal G B R / Deep Y G W)

**Score 91.0:** damage 13.7, sustain 86.8, utility 0.0, penalties −9.5. Unlock: 4 Sovereign Sigils. Slot colors verified in game.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(out of focus)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00880** Grand Burning Scene | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Deep Y | **R00206** Deep Polished Luminous Scene | [Guardian] Character Skill Boosts Damage Negation of Nearby Allies *(wasted on Executor)*; Improved Affinity Damage Negation +1 *(curse: **Taking Damage Causes Sleep Buildup**)* |
| Deep G | **R02046** Deep Grand Tranquil Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing scarlet rot-afflicted enemy +1 *(out of focus; curse: **All Resistances Down**)*; Fire Attack Power Up +4 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |
| Deep W | **R01478** Deep Grand Burning Scene (Red) | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Improved Lightning Damage Negation +2 *(curse: Reduced Strength and Intelligence)*; Improved Blood Loss Resistance +1 |

- **Engine:** the same 3 Sleep + 1 ARD as the Best: 10 sleeps, ~74% Tenacity uptime, ~1.56 regen bars.
- **Curses: 5.** Sleep ×3 and ARD ×1 (the engine); Reduced Strength and Intelligence, near-free. No Dex curse, which is why its penalties are lower.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** yes (R01478 +1).
- **Use it if** you'd rather not lose Dex: one fewer curse, more sustain, but no Sleep in Vicinity (8 fewer damage points). **Sustain swap (90.8):** R01042 Grand Tranquil Scene ([Executor] Roaring restores HP while Art is active; Improved Damage Negation at Low HP; Lightning Attack Power Up +1 *(out of focus)*) in place of R01101 trades Night Invader for a roar heal.

## Other options

- **Sealed Executor's Urn (88.3):** R00156 Polished Luminous Scene (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3) / R01255 Grand Luminous Scene ([Executor] Roaring restores HP while Art is active; HP Recovery From Successful Guarding; Improved Damage Negation at Low HP) / R00880 normal; R02046 / **R01320** Deep Grand Tranquil Scene (Improved Magic Damage Negation +1 *(curse: Reduced Faith and Strength)*; Improved Holy Damage Negation +2 *(curse: **Taking Damage Causes Sleep Buildup**)*; Improved Affinity Damage Negation +1 *(curse: Reduced Damage Negation for Flask Usages)*) / **R01425** Deep Grand Drizzly Scene ([Scholar] Reduced FP consumption when using Character Skill on self *(wasted on Executor)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Magic Attack Power Up +2 *(out of focus)*) deep. 3 Sleep + 1 ARD, 6 curses, no Dormant Powers, rally +1.
- **Executor's Chalice (78.5):** R00823 / **R00363** Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks; Improved Damage Negation at Low HP) / R00880 normal; R00206 / **R00503** Deep Polished Luminous Scene (Flame-Shrouding Cracked Tear in possession at start of expedition; Improved Lightning Damage Negation +1 *(curse: **Taking Damage Causes Sleep Buildup**)*) / R02046 deep. 4 curses, all engine; base rally only. The old 3-engine best (102.1) no longer qualifies.

## Gameplay loop

1. Play the katana aggressively and trade hits. Rally heals back most of what you take if you swing right after getting hit. The respec's extra Vigor makes every hit cost a smaller share of your bar.
2. Every ~2 hits you fall asleep. Tenacity triggers at once (+20% attack) and a 30 s regen stack starts. On the Executor's Goblet, Sleep in Vicinity (R01945) adds +20%.
3. Regen stacks overlap through a fight, on top of the constant regen from R00823.
4. Beast is still the panic button. No top loadout carries Ultimate Art Charging Impaired.

## Trade-offs and unknowns

- **How long a sleeping player is helpless isn't documented** on wiki.gg. The model charges 0.75 points per sleep (−7.5 per fight at the cap). If sleep is short and Tenacity triggers on contact, the cost is lower.
- **Do deflected or guarded hits add buildup?** Unverified. One low-authority source says `Taking Damage` curses don't proc while guarding. If that's true, deflecting with the Cursed Sword starves the engine, and this build should trade hits rather than deflect.
- **Regen stacking cap:** wiki.gg says repeated triggers stack but gives no cap. The model counts at most 10 triggers per fight (`MAX_TRIGGERS`). That cap is why the model sees no engine difference between 3 and 4 engine curses, or between 3 Sleep + 1 ARD and 2 + 2. Your floors (4 engine, 3 Sleep) override it; if 4 copies really outperform in play, `MAX_TRIGGERS` and `PROC_CYCLE["sleep"]` are probably too low.
- **The 4-engine, 3-Sleep floor costs 9.2 points** against the old 3-engine best (102.1), all from relic effects the floor locks out, mostly rally +2 (R01700, R00162) and stacked negation.
- **The respec weight comes from play, not a source.** It's pure HP, modeled as 12% max HP for Vigor +5. If that's right, the Vigor +N tiers (+3 ≈ 5%) are probably undervalued too, and that affects every build script.
- R02046's Fire Attack Power Up +4 does nothing for a physical katana. Arcane −13 from the respec also weakens bleed on the katana.

## Model inputs

| Input | Value | Note |
|---|---|---|
| Damage coverage: all / katana / cursed sword / crit / roar | 1.0 / 0.6 / 0.3 / 0.08 / 0.03 | guesses except "all" |
| Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | guess |
| Fight HP budget / ally factor | 3.0 bars / 0.5 × 2 allies | guess |
| Fight length / hits taken | 150 s / 25 hits | guess |
| Base ailment resistance | 300; floor 40 | guess |
| Buildup per hit | sleep 40, poison 52, rot/blood/frost 44, madness 40, death 32 | wiki.gg |
| All Resistances Down | −80 to every resistance | wiki.gg |
| Proc cycle (proc + immunity) | sleep 15 s, others 20 s | guess |
| Tenacity / regen triggers counted per fight | max 10 | guess |
| Engine floors | 4+ engine curses, 3+ Sleep | your requirements (`--min-engine 4 --min-sleep 3`) |
| Regen per trigger | (0.27% + 3/1200) × 30 s ≈ 0.156 bars | wiki.gg formula, max HP 1200 guessed |
| HP lost per non-sleep proc | poison 0.2, rot 0.3, blood 0.2, frost 0.25, madness 0.3 bars | guess |
| Sleep cost | 0.75 points per sleep | hand-weighted |
| Status Ailment Gauges | +16% average | guess (+4% per 20 s, max 10 stacks, per wiki.gg) |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Executor (Tenacity, Sleep triggers immediately, regen formula and stacking)
- https://eldenring.wiki.gg/wiki/Nightreign:Effects (curse buildup values, All Resistances Down −80, Sleep in Vicinity +16/+20%, Status Ailment Gauges)
- https://www.switchbladegaming.com/elden-ring-nightreign/status-effects-guide-2/ (claims `Taking Damage` curses don't proc while guarding; low authority)
- No community write-up of a sleep Executor turned up in searches (Reddit, guides).
