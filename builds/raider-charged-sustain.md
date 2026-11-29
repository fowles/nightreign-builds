# Raider: Charged Heavy Attacks / Sustain

> Run 2026-10-31 with `scripts/raider_charged.py` (weights, coverage and fight model at the top of the script); re-run 2026-11-28 on the new relic DB. Changes: R00236 is gone, so the best pick swaps in R01060 (78.5 → 78.0), and the Soot-Covered Urn alternative is rebuilt around the new R02012 (73.7 → 75.9). Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply) and the data-tool sizes: the Forgotten Goblet stays on top but jumps to 90.4 (top score 90.7) with three max-HP copies, R00813 and R01257 replacing R00783 and R01060; the Raider's Goblet (81.6) replaces the Soot-Covered Urn as the alternative. Re-scored 2026-11-29 after the shared curse table (melee/ranged split), which also picks up the `Partial HP Restoration +1`/`+2` stacking rule: the Forgotten Goblet pick is now the rally pair R02012 + R00162 with R00851 (90.4 → 93.5), because two `Reduced Rune Acquisition` copies now cost −6 and push out R01257; the Raider's Goblet alternative takes R00467's rally +1 (81.6 → 84.7). Re-run 2026-11-29 with the joint six-slot local search (greedy seeds, then the best single and two-slot swaps across both sides, every candidate scored exactly; not proven optimal), which replaced the split normal/deep search. The normal side is unchanged everywhere, but four deep sides moved: the Forgotten Goblet now takes the rally pair from R00535 + R00462 with R01257 (93.5 → 94.5), the Raider's Goblet takes R00535 + R00467 + R00266 (84.7 → 85.6), and the Chalice (79.8 → 81.8) and Soot-Covered Urn (77.3 → 77.9) changed too. Rules from CLAUDE.md:
> - Attack buffs stack and multiply. Weapon-class buffs each cover only their class's share of damage.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken. Max HP, negation and poise copies stack and multiply; heals count highest tier only, except rally +1 and +2, which stack (≈ 2.53 bars).
> - Damage and sustain share one scale: 0.4 points per 1% of total damage or of effective HP.
> - Stamina is worth 0, including the stamina half of the `[Raider]` Retaliate buff.
> - Meta anchors: Night Invader ≈ +20% damage. Rally is non-negotiable, and every vessel's best loadout carries it.
>
> **No relic boosts charged weapon attacks.** The game has `Improved Charged Sorceries` / `Incantations`, but nothing for charged melee. Searches turned up no such effect, and none exists in the inventory. "Charged" is scored through what feeds charged heavies: `Physical Attack Up`, weapon-class attack power, two-handed stance-breaking, and poise to trade hits while charging. Charged Retaliate (the steaming +50% punch) counts as the `skill` scope.
>
> | Model input | Value | Note |
> |---|---|---|
> | Damage coverage: all | 1.0 | Everything is physical |
> | Weapon share: Greataxe / Colossal Weapon / Great Hammer / Colossal Sword | 0.4 / 0.2 / 0.15 / 0.03 | Guess. The Greataxe is the starting weapon; the others need drops |
> | Coverage: skill (Retaliate) / crit / initial light attack | 0.15 / 0.03 / 0.04 | Guess |
> | `[Raider]` Retaliate attack buff | +10% × 0.5 uptime = 5% | Uptime guessed |
> | `Taking attacks improves attack power` | 5% | Guess: ~10% × 0.5 uptime |
> | `[Raider] Hit With Character Skill to Reduce Enemy Attack Power` | 5.2% negation of all damage | −13% × 0.4 uptime (guess). The ally benefit isn't scored. |
> | Two-handed stance-breaking | 4 points | Hand-weighted |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess |
> | Fight HP budget | 3.0 max-HP bars | Guess |
> | Ally factor | 0.5 per ally, 2 allies | Guess |
>
> Character reference: [characters/raider.md](../characters/raider.md).

**Goal:** a two-handed heavy weapon (starting Greataxe, or a Colossal Weapon or Great Hammer that drops) that lands charged heavy attacks for stagger. It eats hits through Retaliate, then cashes in charged counters, and stays healthy through long Deep of Night fights.

Best loadout per vessel (all carry rally):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 94.5 | 13.8 | 91.2 | 5.5 | −16.0 |
| Raider's Goblet | 85.6 | 13.0 | 75.5 | 5.5 | −8.5 |
| Raider's Chalice | 81.8 | 0.0 | 86.8 | 0.5 | −5.5 |
| Raider's Urn | 80.8 | 10.0 | 63.8 | 8.5 | −1.5 |
| Soot-Covered Raider's Urn | 77.9 | 19.4 | 75.0 | 10.0 | −26.5 |
| Scadutree Grail | 76.5 | 8.0 | 69.0 | 0.5 | −1.0 |
| Decrepit Raider's Goblet | 74.5 | 34.1 | 43.3 | 7.0 | −9.9 |
| Spirit Shelter Grail | 73.3 | 10.0 | 56.8 | 8.0 | −1.5 |
| Sealed Raider's Urn | 72.4 | 21.4 | 53.4 | 8.5 | −11.0 |
| Giant's Cradle Grail | 69.0 | 25.6 | 42.4 | 10.0 | −9.0 |
| Sacred Erdtree Grail | 66.0 | 19.4 | 46.9 | 7.0 | −7.3 |

**What changed (2026-11-29):** two rules and the new search moved the picks.
- **Rally +1 and +2 stack** (≈ 2.53 bars a fight, against 2.025 for +2 alone). Every vessel that can fit both rose: the Raider's Urn (+3.7, now R00162 + R02012), Spirit Shelter, the Decrepit and Sealed Urns, and both picks below.
- **The joint search (later the same day)** found deep sides the split search had cut: R00535 (the `[Raider]` Retaliate debuff plus rally +2, cursed with `Continuous HP Loss`, which R00823's `Continuous HP Recovery` offsets to −2) now anchors the Forgotten Goblet, Raider's Goblet and Chalice picks.
- **The shared curse table.** Two `Reduced Rune Acquisition` copies now cost −6 (one costs −1), against −3 before. That's what decides the Forgotten Goblet: R00162 / R01257 / R02012 would have scored 96.1 under the old table and now scores 93.1, below that day's pick (93.5). `Ultimate Art Charging Impaired` dropped from −4 to −3, which helps R00467. `Lower Attack When Below Max HP` (−5) and `Near Death Reduces Max HP` (−4) are unchanged.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 94.5:** damage 13.8, sustain 91.2, utility 5.5, penalties −16.0. The vessel's top score, with the rally pair, but 6 curses: only 1.0 point above the 3-curse previous pick (below).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep R | **R00535** Deep Polished Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00462** Deep Polished Tranquil Scene (Green) | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)* |

- **Sustain:** the rally +1/+2 pair, three `Increased Maximum HP` copies (R00823, R00813, R01257) that multiply, physical and affinity negation +1, the Retaliate debuff, continuous and low-HP regen, and team flask heals. No improved flask healing (R02012 is out).
- **Damage:** Night Invader and `Physical Attack Up +4`.
- **Curses: 6, no duplicates.**
  - Lower Attack When Below Max HP (−5): on a character Fighter's Resolve keeps low, this bites often.
  - All Resistances Down (−3), Reduced Strength and Intelligence (−2.5: Strength is Raider's scaling stat), Reduced Damage Negation for Flask Usages (−2.5).
  - Continuous HP Loss (−2): offset by R00823's `Continuous HP Recovery`; without that regen it would be debilitating.
  - Reduced Rune Acquisition (−1, one copy).
  - No `Taking Damage` buildup, no Ultimate Art Charging Impaired, no Near Death curse.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00535 (+2) and R00462 (+1), stacking.
- **Runner-up (94.0, 6 curses):** **R00531** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)*) in Deep W instead of R00462. More damage (20.2) for less sustain (82.8), and a second Strength curse.
- **Previous pick (93.5, 3 curses), the low-curse choice:** **R00162** Deep Polished Burning Scene (Red) (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.) in Deep R, **R02012** Deep Grand Tranquil Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration) in Deep G, **R00851** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Raider)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2) in Deep W. Damage 10.9, sustain 82.6, penalties −5.5: Near Death Reduces Max HP (−4), Reduced Rune Acquisition (−1), Repeated Evasions Lower Damage Negation (−0.5). It keeps improved flasks and drops Lower Attack, the Strength curse, All Resistances Down and the HP drain, for 1.0 point. If the 6-curse pick feels bad in play, this is the swap.
- **Other versions:**
  - **93.1, 5 curses:** R00162 / R01257 / R02012 on the deep side; the second Reduced Rune Acquisition costs −6 for the pair. The 2026-11-28 pick (R01860 / R01257 / R00162) scores 90.4.
  - **91.7, 3 near-free curses (−2.0):** R00162 / R02012 / **R00266** Deep Polished Luminous Scene (Yellow) (Improved Sorceries *(off-focus, 0)*; Improved Physical Damage Negation +2 *(curse: Reduced Dexterity and Faith)*). It swaps R00851's Near Death curse and +2 attack for physical negation. With **R01060** (the earlier low-curse pick) in place of R00266 it scores 90.6.
  - **88.5, 2 curses:** R00162 / R02012 / **R01745** Deep Grand Tranquil Scene (Improved Poise & Damage Negation When Knocked Back by Damage; Improved Blood Loss Resistance +1; Improved Affinity Damage Negation). With **R01089** (Improved Flask HP Restoration; Poise +3; Holy Damage Negation Up) instead: 87.9.

**Loop:** open on a charged heavy, or hold Retaliate through the boss's string so the next one comes out charged (R00535 then cuts that enemy's damage 13% for 13 s). Every hit landed after taking damage pays back through the rally pair, and the stacked max HP, negation and regen cover the stretches where Fighter's Resolve keeps you at low HP. R00823's regen also pays for R00535's HP drain. Night Invader kills bank the +20% for the rest of the run.

**Trade-offs:** this is the sustain end of the build, and the most cursed pick in the file. Damage is Night Invader plus `Physical Attack Up +4`, and `Lower Attack When Below Max HP` takes some of that back whenever you're hurt, which on Raider is most of the time. All Resistances Down makes status buildup land faster, the Strength curse trims scaling, and drinking a flask briefly lowers negation. Totem Stela gets Auto Charge +3 but no duration extension. The 3-curse previous pick gives up only 1.0 point.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y)

**Score 85.6:** damage 13.0, sustain 75.5, utility 5.5, penalties −8.5. 8.9 points behind the pick. It's the previous alternative (84.7) with R00535 and R00266 in place of R01860 and R00128: it drops R00128's `Physical Attack Up +4` and Vigor curse, and with them its damage edge, for the Retaliate debuff and physical negation +2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00535** Deep Polished Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)* |
| Deep B | **R00467** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: **Ultimate Art Charging Impaired**)* |
| Deep Y | **R00266** Deep Polished Luminous Scene | Improved Sorceries *(off-focus, 0)*; Improved Physical Damage Negation +2 *(curse: Reduced Dexterity and Faith)* |

- **Curses: 4, no duplicates.**
  - Ultimate Art Charging Impaired (−3): −15% Art gauge gain (Fextralife). Totem Stela is a bonus on this build, not the core loop; skip this pick if you lean on it.
  - Reduced Flask HP Restoration (−3): real, but mild next to the rally pair.
  - Continuous HP Loss (−2): offset by R00823's `Continuous HP Recovery`.
  - Reduced Dexterity and Faith: near-free (−0.5).
  - No Strength or Vigor loss, no `Lower Attack When Below Max HP`.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00535 (+2) and R00467 (+1), stacking.
- **Runner-up (85.4, 4 curses):** **R00191** Deep Polished Luminous Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Raider)*; Increased Maximum HP *(curse: All Resistances Down)*) in Deep Y.
- **Damage-leaning version (84.7, 4 curses):** the previous pick, **R01860** Deep Grand Burning Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP) / R00467 / **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*). Damage 19.4, the most of the top vessels, but the Vigor curse costs about −5% max HP.
- **Without the Art curse (81.6, 3 curses):** R01860 / **R01437** Deep Grand Drizzly Scene (Increased rune acquisition for self and allies *(scored 0)*; Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Death Blight Resistance *(scored 0)*) / R00128. Rally +2 only, but no Art or flask curse.

**Loop:** the same Retaliate → charged counter rhythm, with the Retaliate debuff from R00535 and physical negation +2 from R00266 to trade hits while charging. Charged heavies hit slightly softer than the pick's (`Physical Attack Up +3` against `+4`).

**Trade-offs:** two max-HP copies against three, no affinity negation, and a flask curse, so about 16 sustain points less. Totem Stela charges 15% slower. Fewer and milder curses than the pick, though: no Strength loss and no `Lower Attack When Below Max HP`.

## Unknowns

- Every effect size marked "guess" in the script, especially the uptimes of the `[Raider]` attack buff and the Retaliate debuff. Raising either moves the tagged relics up.
- Whether a big HP drop (Fighter's Resolve, post-1.03.2) stacks with `Taking attacks improves attack power`. Its exact numbers are **unverified**.
- Retaliate's cooldown isn't published, so Cooldown Reduction is hand-weighted.
- Vessel slot colors come from the game's chalice table (reference/vessels.json). Check them against the in-game Relic Rites screen if something looks off.
