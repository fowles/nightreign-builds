# Executor: Sleep Engine

> Generated 2026-10-31 with `scripts/executor_sleep.py --min-engine 3`; re-run 2026-11-28 on the new relic DB (plus `--min-engine 4` and `--min-engine 1` for comparison). New relic R02046 carries the regen plus both engine curses, so the best is now the Executor's Chalice at 102.1 (tied with the Sealed Urn), up from the Forgotten Goblet's 96.8, and 4 engine curses are possible for the first time. Re-run 2026-11-28 with defensive stacking (damage negation, poise and `Increased Maximum HP` copies now multiply instead of counting the highest tier only) and the data-tool sizes ([reference/stacking-data.md](../reference/stacking-data.md)): the two 102.1 loadouts are unchanged. Stacked max-HP copies lift the Forgotten Goblet (100.4 → 101.9, 8 curses) and the Soot-Covered Urn (96.2 → 99.7) to new loadouts, and the 4-engine Chalice to 95.1. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the Chalice best is unchanged at 102.1, but the Sealed Urn drops to 100.2 (`Lower Attack When Below Max HP` −3 → −5) and no longer ties; the Forgotten Goblet (100.7) and Executor's Goblet (99.1) take new loadouts, and without the floor the Soot-Covered Urn's 2-engine loadout rises to 104.9 by pairing rally +1 and +2. Character reference: [characters/executor.md](../characters/executor.md). Tenacity's regen now softens this build's other buildup curses (poison/rot ×0.25 of the shared melee value, frost/blood loss ×0.75, Madness −6 instead of disqualifying). No loadout carries one, so no score moved.

**Goal:** a curse build that *wants* to fall asleep. Each Sleep proc triggers Tenacity right away (+20% attack and +8 stamina/s for 20 s, wiki.gg). `[Executor] Slowly Restore HP upon Ability Activation` then adds a stacking regen on every trigger: (0.27% max HP + 3) per second for 30 s (wiki.gg). `Taking Damage Causes Sleep Buildup` (+40 sleep per hit taken) and `All Resistances Down` (−80 to every resistance) are the fuel. The more copies you carry, the more procs you get.

**Requirements you set (enforced by the search):**
- the `[Executor] Slowly Restore HP upon Ability Activation` effect
- at least one `Taking Damage Causes Sleep Buildup`
- 3+ engine curses (Sleep + All Resistances Down) via `--min-engine 3`. You said 4–5 is ideal.
- caution with other `Taking Damage Causes X` curses. The model makes them cost HP on every proc, and each All Resistances Down makes them proc more.

## Inventory ceiling: 4 engine curses

- **4 engine curses is now possible; 5 is not.** Engine curses only appear on deep relics. You own 93 Sleep/ARD relics (45 Sleep curses, 49 ARD curses). 92 carry exactly one; **R02046** carries two (ARD and Sleep on different effects). Three deep slots give at most 2 + 1 + 1 = 4, and every 4-engine loadout needs R02046.
- **Two regen relics carry an engine curse:** R00521 (deep blue, Sleep) and R02046 (deep green, ARD + Sleep). Any 3-engine loadout needs one of them, so it needs a blue, green or white deep slot. That rules out the Executor's Urn, the Decrepit Goblet, the Erdtree Grail and the Scadutree Grail. The Chalice (deep Y Y G) now qualifies through R02046.

## Results

Best 3-engine loadout per vessel:

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Executor's Chalice | 102.1 | 4.6 | 108.1 | 0.0 | −10.6 |
| Forgotten Executor's Goblet | 100.7 | 4.6 | 108.4 | 0.0 | −12.2 |
| Sealed Executor's Urn | 100.2 | 20.2 | 89.8 | 5.0 | −14.9 |
| Soot-Covered Executor's Urn | 99.7 | 4.8 | 106.9 | 0.0 | −11.9 |
| Executor's Goblet | 99.1 | 13.7 | 94.2 | 0.0 | −8.8 |
| Giant's Cradle Grail | 88.8 | 22.9 | 72.1 | 2.0 | −8.3 |
| Spirit Shelter Grail | 83.3 | 26.7 | 74.6 | 0.0 | −17.9 |

Best 4-engine loadout per vessel (`--min-engine 4`):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Executor's Goblet | 96.6 | 4.8 | 104.1 | 0.0 | −12.3 |
| Executor's Chalice | 95.1 | 4.8 | 106.5 | 3.0 | −19.2 |
| Executor's Goblet | 94.6 | 19.4 | 86.8 | 0.0 | −11.6 |
| Sealed Executor's Urn | 93.0 | 21.8 | 82.8 | 5.0 | −16.6 |
| Spirit Shelter Grail | 72.8 | 13.7 | 75.6 | 0.0 | −16.5 |

**The floor changes the top pick.** Without it (`--min-engine 1`), the Chalice keeps its 102.1 loadout, but the Soot-Covered Urn beats it at **104.9** with only 2 engine curses (2 Sleep, no ARD, 4 curses): R00813 Night of the Fathom (Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies) / R00880 / R00823 normal, and **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.) / R01478 / R00521 deep. It stacks two max-HP copies, which multiply, and pairs rally +2 (R00162) with +1 (R01478), which stack. The Executor's Goblet no longer prefers 2 engine curses: its best without the floor is its 3-engine 99.1. The Soot-Covered pick falls below your 3-engine floor, so it isn't the pick. A 4th engine curse costs 4.1–7.2 points on each vessel (10.5 on the Spirit Shelter Grail), because the trigger cap (below) is already reached at 3. You've played this build and say more copies is better; if 4 copies really outperform, `MAX_TRIGGERS` and `PROC_CYCLE["sleep"]` are probably too low.

Utility, poise, the per-sleep cost and the respec relic are hand-weighted.

> **Re-scored 2026-10-31:**
> - `Reduced Damage Negation After Evading` is now −8 instead of −1, per the updated CLAUDE.md curse rules: a failed roll costs far more damage. The old top pick used a relic carrying that curse (no longer owned), so it's gone. Since 2026-11-29 the shared curse table makes it disqualifying.
> - `[Executor] Improved Vigor and Endurance, Reduced Arcane` is now worth a 12% max-HP gain instead of 0.5 points. Its value is purely HP: Vigor +5, sized up from a linear ~8% to 12% because you find the extra HP very helpful in play. The Arcane −13 bleed loss is ignored, because the sleep engine carries the damage. **R00880** (standard, red, no curses) is in every top loadout. Your deep copies (R00396, R01946, R01977, R01982, R02038) would take a deep slot that the engine and rally need; none makes a top 3-engine loadout.
> - **Search fix:** normal-slot triples were shortlisted by their own score, which credits base rally in full even though the deep +1 copy makes it worthless. Rally-less triples fell off the shortlist, so R01898 (rally, Vigor +2, Poise +2) kept getting picked over better relics, as you spotted. The script now shortlists triples with and without rally separately. Every vessel gained 4–12 points.

## Best: Executor's Chalice (Normal B Y W / Deep Y Y G)

**Score 102.1:** damage 4.6, sustain 108.1, utility 0.0, penalties −10.6. Unlock: Executor Remembrance 1. Slot colors from the game's chalice table (`reference/vessels.json`).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R01255** Grand Luminous Scene | [Executor] Roaring restores HP while Art is active; HP Recovery From Successful Guarding; Improved Damage Negation at Low HP |
| Normal W | **R00880** Grand Burning Scene (Red) | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Deep Y | **R01700** Deep Grand Luminous Scene | FP Restoration upon Straight Sword Attacks *(out of focus)*; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Rune Acquisition)*; Improved Gravity Sorcery *(out of focus)* |
| Deep Y | **R01191** Deep Grand Luminous Scene | HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Faith and Strength)*; Attack power up when facing scarlet rot-afflicted enemy *(out of focus)*; Improved Physical Damage Negation +2 *(curse: **All Resistances Down**)* |
| Deep G | **R02046** Deep Grand Tranquil Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing scarlet rot-afflicted enemy +1 *(out of focus; curse: **All Resistances Down**)*; Fire Attack Power Up +4 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |

- **Engine:** 1 Sleep + 2 ARD = 3. Sleep resistance 300 → 140 (guess), so 40 buildup per hit procs every ~3.5 hits: about 7 sleeps a fight. The two ARD also let enemy ailments land more often (~2 extra triggers), for ~9 triggers in all, just under the cap of 10. Tenacity uptime is ~71% (+11.4% damage over a curse-free Executor), and regen heals ~1.45 max-HP bars per fight. HP lost to non-sleep procs is small (~0.09 bars).
- **Curses: 5.**
  - Sleep ×1 and ARD ×2: the engine.
  - Reduced Rune Acquisition: −1.
  - Reduced Faith and Strength: near-free (Faith D, Str C).
  - No other `Taking Damage Causes X` curses, no `Reduced Damage Negation After Evading`, no Death, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** yes (R01700 +2).
- **Why this over the Sealed Urn (1.9 points higher; they tied before the shared curse table):** one fewer curse, no `Lower Attack When Below Max HP` on a build that trades hits on purpose, rally +2 instead of +1, and Dark Night of the Fathom's regen. The Urn sleeps more and hits harder; see below.
- **Damage swap for the yellow normal slot (101.3, a near-tie):** **R00156** Polished Luminous Scene (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3) replaces R01255. It trades the roar heal, guard heal and low-HP negation for the Night Invader stack and faster Beast (damage 13.5, sustain 93.3, utility 5.0). Take this if you'd rather kill faster.

## Alternative: Sealed Executor's Urn (Normal Y Y R / Deep G G B)

**Score 100.2:** damage 20.2, sustain 89.8, utility 5.0, penalties −14.9. Unlock: 4 Sovereign Sigils. Third on score now, behind the Forgotten Goblet (100.7, below), but the damage-leaning choice.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal Y | **R01255** Grand Luminous Scene | [Executor] Roaring restores HP while Art is active; HP Recovery From Successful Guarding; Improved Damage Negation at Low HP |
| Normal R | **R00880** Grand Burning Scene | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Deep G | **R02046** Deep Grand Tranquil Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing scarlet rot-afflicted enemy +1 *(out of focus; curse: **All Resistances Down**)*; Fire Attack Power Up +4 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep B | **R01425** Deep Grand Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self *(wasted on Executor)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Magic Attack Power Up +2 *(out of focus)* |

- **Engine:** 2 Sleep + 1 ARD = 3. Sleep resistance 300 → 220 (guess), so 80 buildup per hit procs every ~2.75 hits: about 9 sleeps a fight, and with enemy ailments the triggers hit the cap of 10. Tenacity uptime is ~74% (+11.9% damage), and regen heals ~1.56 max-HP bars per fight.
- **Curses: 6.**
  - Sleep ×2 and ARD ×1: the engine.
  - Lower Attack When Below Max HP: −5 (the shared melee value, up from −3). It's −8.5% attack at ≤85% HP, which this build often is, and it sits on the Physical Attack Up +4 that carries the damage.
  - Reduced Rune Acquisition: −1. Reduced Strength and Intelligence: near-free.
  - No other `Taking Damage Causes X` curses, no `Reduced Damage Negation After Evading`, no Death, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** yes (R01425 +1).
- **Use it if** you want more sleeps per fight and more damage (20.2: Night Invader, Physical Attack Up +4, Tenacity). It has no Dark Night of the Fathom, so passive regen is lower.

## Other options

- **Forgotten Executor's Goblet (100.7, colors verified in game):** damage 4.6, sustain 108.4, utility 0.0, penalties −12.2. Normal: **R01042** Grand Tranquil Scene ([Executor] Roaring restores HP while Art is active; Improved Damage Negation at Low HP; Lightning Attack Power Up +1 *(out of focus)*) / R00823 / R00880. Deep: **R01191** Deep Grand Luminous Scene (HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Faith and Strength)*; Attack power up when facing scarlet rot-afflicted enemy *(out of focus)*; Improved Physical Damage Negation +2 *(curse: **All Resistances Down**)*), **R00462** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: **All Resistances Down**)*), and **R00521** Deep Polished Drizzly Scene (**[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing poison-afflicted enemy +1 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)*) in the white slot. 1 Sleep + 2 ARD, 5 curses, no Dormant Powers, rally +1. The previous 8-curse pick here (R01101 / R00823 / R00880 with R01684 / R01257 / R02046) drops to 99.9: it carried `Lower Attack When Below Max HP`, now −5. The near-tie is R01191 / R02046 / **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation, fine per CLAUDE.md)*; Max HP increased for each great enemy defeated at a Great Church.) in the deep slots, 5 curses, 100.4, with rally +2 and no flask curse.
- **Executor's Goblet (99.1):** R00880 / R00823 / **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(out of focus)*; Attack power increased for each Night Invader defeated; Strength +2) normal; R00162 / **R01425** Deep Grand Drizzly Scene ([Scholar] Reduced FP consumption when using Character Skill on self *(wasted on Executor)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Magic Attack Power Up +2 *(out of focus)*) / R02046 deep. 2 Sleep + 1 ARD, 4 curses, no Dormant Powers, rally +2 and +1 (they stack). It replaces the previous R00306 pick (98.2), which re-scores the same.

### Pure-sleep option: Soot-Covered Executor's Urn (Normal R R B / Deep R R B)

**Score 96.2:** damage 22.2, sustain 85.1, utility 0.0, penalties −11.0. Its score is unchanged, but it's no longer this vessel's best: the Soot-Covered Urn's top loadout is now 99.7 (R00813 Night of the Fathom: Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies, in place of R00844; R00260 Deep Polished Burning Scene: Improved Affinity Attack Power +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **All Resistances Down**)*, in place of R01605; R00880, R00823, R01478, R00521 as below), which stacks a second max-HP copy and runs 2 Sleep + 1 ARD with 5 curses. This section keeps the pure-sleep version: **3 Sleep curses and no All Resistances Down**.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00880** Grand Burning Scene | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R01478** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Improved Lightning Damage Negation +2 *(curse: Reduced Strength and Intelligence)*; Improved Blood Loss Resistance +1 |
| Deep R | **R01605** Deep Grand Burning Scene | [Wylder] Character Skill inflicts Blood Loss *(wasted on Executor)*; Attack power up when facing frostbite-afflicted enemy +2 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)*; **Sleep in Vicinity Improves Attack Power +1** *(curse: Reduced Dexterity and Faith)* |
| Deep B | **R00521** Deep Polished Drizzly Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing poison-afflicted enemy +1 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |

- **Engine:** 3 Sleep, 0 ARD. 120 sleep per hit against 300 resistance means a proc every ~2.5 hits, so ~10 sleeps a fight (the cap). Without ARD, enemy-inflicted bleed, frost and poison don't land any more often than normal. `Sleep in Vicinity Improves Attack Power +1` (+20%, ~72% uptime) and The Night of Dregs' ailment-gauge ramp carry the damage.
- **Curses: 5.** The three Sleep curses, plus:
  - Reduced Dexterity and Faith: −3. Dex is an S stat.
  - Reduced Strength and Intelligence: near-free.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** yes (R01478 +1).

### 4 engine curses: Forgotten Executor's Goblet (Normal G B R / Deep Y G W)

**Score 96.6:** damage 4.8, sustain 104.1, utility 0.0, penalties −12.3. The best 4-engine loadout, 5.5 below the Best. Slot colors verified in game.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01042** Grand Tranquil Scene | [Executor] Roaring restores HP while Art is active; Improved Damage Negation at Low HP; Lightning Attack Power Up +1 *(out of focus)* |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00880** Grand Burning Scene | **[Executor] Improved Vigor and Endurance, Reduced Arcane**; Vigor +3; Endurance +3 *(stamina: worth 0)* |
| Deep Y | **R01191** Deep Grand Luminous Scene | HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Faith and Strength)*; Attack power up when facing scarlet rot-afflicted enemy *(out of focus)*; Improved Physical Damage Negation +2 *(curse: **All Resistances Down**)* |
| Deep G | **R02046** Deep Grand Tranquil Scene | **[Executor] Slowly Restore HP upon Ability Activation**; Attack power up when facing scarlet rot-afflicted enemy +1 *(out of focus; curse: **All Resistances Down**)*; Fire Attack Power Up +4 *(out of focus; curse: **Taking Damage Causes Sleep Buildup**)* |
| Deep W | **R01478** Deep Grand Burning Scene (Red) | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: **Taking Damage Causes Sleep Buildup**)*; Improved Lightning Damage Negation +2 *(curse: Reduced Strength and Intelligence)*; Improved Blood Loss Resistance +1 |

- **Engine:** 2 Sleep + 2 ARD = 4. Sleep resistance 300 → 140 (guess) against 80 buildup per hit: a proc every ~1.75 hits, so sleeps hit the cap of 10. Tenacity uptime ~74% (+11.9%), regen ~1.56 bars.
- **Curses: 6.** Sleep ×2 and ARD ×2 (the engine); Reduced Faith and Strength and Reduced Strength and Intelligence, both near-free. No other `Taking Damage Causes X` curses, no `Reduced Damage Negation After Evading`.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** yes (R01478 +1).
- **Why it scores lower:** the model already caps triggers at 10 with 3 engine curses, so the 4th adds only more sleeps (each costs 0.75 points) and the rally drops from +2 to +1. If sleeps are short or the trigger cap is higher, this is the one to try.

## Gameplay loop

1. Play the katana aggressively and trade hits. Rally heals back most of what you take if you swing right after getting hit. The respec's extra Vigor makes every hit cost a smaller share of your bar. On the Chalice, guarding and thrusting counters heal too (R01255, R01191).
2. Every ~3 hits you fall asleep. Tenacity triggers at once (+20% attack) and a 30 s regen stack starts. On the Soot-Covered Urn, Sleep in Vicinity (R01605) adds +20%.
3. Regen stacks overlap through a fight, on top of the constant regen from R00823.
4. Beast is still the panic button, and on the Chalice, Sealed Urn and Forgotten Goblet each roar heals 15% for you and nearby allies. No loadout carries Ultimate Art Charging Impaired (now −3 under the shared curse table, no longer disqualifying).

## Trade-offs and unknowns

- **How long a sleeping player is helpless isn't documented** on wiki.gg. The model charges 0.75 points per sleep (−5.3 to −7.5 per fight). If sleep is short and Tenacity triggers on contact, the cost is lower and more engine curses score better.
- **Do deflected or guarded hits add buildup?** Unverified. One low-authority source says `Taking Damage` curses don't proc while guarding. If that's true, deflecting with the Cursed Sword starves the engine, and this build should trade hits rather than deflect.
- **Regen stacking cap:** wiki.gg says repeated triggers stack but gives no cap. The model counts at most 10 triggers per fight (`MAX_TRIGGERS`). That cap is why the 4th engine curse loses points in the model.
- **The respec weight comes from play, not a source.** It's pure HP, modeled as 12% max HP for Vigor +5. If that's right, the Vigor +N tiers (+3 ≈ 5%) are probably undervalued too, and that affects every build script.
- **The Chalice build is almost all sustain:** 4.6 damage points, all from Tenacity. R02046's Fire Attack Power Up +4 does nothing for a physical katana. The Sealed Urn (20.2), the Soot-Covered Urn (22.2) and the R00156 swap (13.5) trade some sustain for damage. Arcane −13 also weakens bleed on the katana.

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
| Regen per trigger | (0.27% + 3/1200) × 30 s ≈ 0.156 bars | wiki.gg formula, max HP 1200 guessed |
| HP lost per non-sleep proc | poison 0.2, rot 0.3, blood 0.2, frost 0.25, madness 0.3 bars | guess |
| Sleep cost | 0.75 points per sleep | hand-weighted |
| Status Ailment Gauges | +16% average | guess (+4% per 20 s, max 10 stacks, per wiki.gg) |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Executor (Tenacity, Sleep triggers immediately, regen formula and stacking)
- https://eldenring.wiki.gg/wiki/Nightreign:Effects (curse buildup values, All Resistances Down −80, Sleep in Vicinity +16/+20%, Status Ailment Gauges)
- https://www.switchbladegaming.com/elden-ring-nightreign/status-effects-guide-2/ (claims `Taking Damage` curses don't proc while guarding; low authority)
- No community write-up of a sleep Executor turned up in searches (Reddit, guides).
