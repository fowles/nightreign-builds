# Raider: Charged Heavy Attacks / Sustain

> Run 2026-10-31 with `scripts/raider_charged.py` (weights, coverage and fight model at the top of the script); re-run 2026-11-28 on the new relic DB. Changes: R00236 is gone, so the best pick swaps in R01060 (78.5 → 78.0), and the Soot-Covered Urn alternative is rebuilt around the new R02012 (73.7 → 75.9). Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply) and the data-tool sizes: the Forgotten Goblet stays on top but jumps to 90.4 (top score 90.7) with three max-HP copies, R00813 and R01257 replacing R00783 and R01060; the Raider's Goblet (81.6) replaces the Soot-Covered Urn as the alternative. Re-scored 2026-11-29 after the shared curse table (melee/ranged split), which also picks up the `Partial HP Restoration +1`/`+2` stacking rule: the Forgotten Goblet pick is now the rally pair R02012 + R00162 with R00851 (90.4 → 93.5), because two `Reduced Rune Acquisition` copies now cost −6 and push out R01257; the Raider's Goblet alternative takes R00467's rally +1 (81.6 → 84.7). Rules from CLAUDE.md:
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
| Forgotten Raider's Goblet | 93.5 | 10.9 | 82.6 | 5.5 | −5.5 |
| Raider's Goblet | 84.7 | 19.4 | 71.6 | 5.5 | −11.9 |
| Raider's Urn | 80.8 | 10.0 | 63.8 | 8.5 | −1.5 |
| Raider's Chalice | 79.8 | 0.0 | 83.3 | 0.5 | −4.0 |
| Soot-Covered Raider's Urn | 77.3 | 19.4 | 62.9 | 10.0 | −15.0 |
| Scadutree Grail | 76.5 | 8.0 | 69.0 | 0.5 | −1.0 |
| Decrepit Raider's Goblet | 74.5 | 34.1 | 43.3 | 7.0 | −9.9 |
| Spirit Shelter Grail | 73.3 | 10.0 | 56.8 | 8.0 | −1.5 |
| Sealed Raider's Urn | 72.4 | 21.4 | 53.4 | 8.5 | −11.0 |
| Giant's Cradle Grail | 69.0 | 25.6 | 42.4 | 10.0 | −9.0 |
| Sacred Erdtree Grail | 66.0 | 19.4 | 46.9 | 7.0 | −7.3 |

**What changed (2026-11-29):** two rules moved the picks.
- **Rally +1 and +2 stack** (≈ 2.53 bars a fight, against 2.025 for +2 alone). Every vessel that can fit both rose: the Raider's Urn (+3.7, now R00162 + R02012), Spirit Shelter, the Decrepit and Sealed Urns, and both picks below.
- **The shared curse table.** Two `Reduced Rune Acquisition` copies now cost −6 (one costs −1), against −3 before. That's what decides the Forgotten Goblet: R00162 / R01257 / R02012 would have scored 96.1 under the old table and now scores 93.1, below the pick. `Ultimate Art Charging Impaired` dropped from −4 to −3, which helps R00467. `Lower Attack When Below Max HP` (−5) and `Near Death Reduces Max HP` (−4) are unchanged.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 93.5:** damage 10.9, sustain 82.6, utility 5.5, penalties −5.5. The vessel's top score, with 3 curses and the rally pair.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Raider)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |
| Deep W | **R00162** Deep Polished Burning Scene (Red) | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Sustain:** the rally +1/+2 pair, three `Increased Maximum HP` copies (R00823, R00813, R00851) that multiply, improved flask healing, continuous and low-HP regen, the Retaliate debuff, and team flask heals.
- **Damage:** Night Invader and `Physical Attack Up +2`.
- **Curses: 3, no duplicates.**
  - Near Death Reduces Max HP (−4): a real cost on a character who lives low.
  - Reduced Rune Acquisition (−1, one copy), Repeated Evasions Lower Damage Negation (−0.5, only on chained dodges).
  - No `Taking Damage` buildup, no Ultimate Art Charging Impaired, no `Lower Attack When Below Max HP`, no Strength loss.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R02012 (+1) and R00162 (+2), stacking.
- **Runner-up (93.1, 5 curses):** **R00162** in Deep R, **R01257** Deep Grand Tranquil Scene (Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*) in Deep G, R02012 in Deep W. More damage (13.8) and sustain (87.8), but `Lower Attack When Below Max HP` (−5), a Strength curse (−2.5) and a second Reduced Rune Acquisition (−6 for the pair). 0.4 points behind, with two more curses.
- **Previous picks:** the last file's pick (R01860 / R01257 / R00162 on the deep side) still scores 90.4; its top score (R00851 / R01257 / R02012) drops from 90.7 to 87.7 on the doubled rune curse.
- **Low-curse versions:**
  - **90.6, 3 near-free curses (−2.0):** R00162 / **R01060** Deep Grand Tranquil Scene ([Executor] Slowly Restore HP upon Ability Activation *(wasted on Raider)*; Sleep in Vicinity Improves Attack Power *(off-focus, 0)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)*) / R02012 on the deep side. It swaps R00851's Near Death curse and +2 attack for physical negation.
  - **87.9, 2 curses:** the same with **R01089** Deep Grand Tranquil Scene (Improved Flask HP Restoration; Poise +3; Holy Damage Negation Up) in place of R01060.
  - If `Near Death Reduces Max HP` bothers you in play, the 90.6 version is the swap: 2.9 points, all of it R00851's max-HP copy and attack.

**Loop:** open on a charged heavy, or hold Retaliate through the boss's string so the next one comes out charged (R02012 then cuts that enemy's damage 13% for 13 s). Every hit landed after taking damage pays back through the rally pair, and the stacked max HP, regen and improved flasks cover the stretches where Fighter's Resolve keeps you at low HP. Night Invader kills bank the +20% for the rest of the run.

**Trade-offs:** this is the sustain end of the build. Damage is Night Invader plus `Physical Attack Up +2`, the least of any top vessel. `Near Death Reduces Max HP` bites exactly when Fighter's Resolve has you low. R00813 replaces R00783's Strength +3. Totem Stela gets Auto Charge +3 but no duration extension.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), damage-leaning

**Score 84.7:** damage 19.4, sustain 71.6, utility 5.5, penalties −11.9. 8.8 points behind the pick, with the most damage of the top vessels: two `Physical Attack Up` (+3, +4) and Night Invader, with the rally pair and two max-HP copies. It's the previous alternative with R00467 in place of R01437 (81.6 → 84.7): the rally pair now counts, and the Art curse costs −3 instead of −4.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep B | **R00467** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: **Ultimate Art Charging Impaired**)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 4, no duplicates.**
  - Reduced Vigor and Arcane is the biggest cost: Vigor is A, scored as about −5% max HP inside the eHP product (Arcane is free).
  - Ultimate Art Charging Impaired (−3): −15% Art gauge gain (Fextralife). Totem Stela is a bonus on this build, not the core loop; skip this pick if you lean on it.
  - Reduced Flask HP Restoration (−3): real, but mild next to the rally pair.
  - Reduced Intelligence and Dexterity: near-free (−0.5).
  - No Strength loss, no `Lower Attack When Below Max HP`.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00467 (+1) and R00128 (+2), stacking.
- **Without the Art curse (81.6, 3 curses):** the previous pick, **R01437** Deep Grand Drizzly Scene (Increased rune acquisition for self and allies *(scored 0)*; Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Death Blight Resistance *(scored 0)*) in Deep B. Rally +2 only, but no Art or flask curse.

**Loop:** the same Retaliate → charged counter rhythm, with charged heavies hitting about 17% harder than the pick's (`Physical Attack Up +3` and `+4` against `+2`), and the Retaliate debuff and low-HP negation from R01860.

**Trade-offs:** two max-HP copies against three, no improved flasks (and a flask curse instead), so about 11 sustain points less. The Vigor curse shaves ~5% max HP, and Totem Stela charges 15% slower.

## Unknowns

- Every effect size marked "guess" in the script, especially the uptimes of the `[Raider]` attack buff and the Retaliate debuff. Raising either moves the tagged relics up.
- Whether a big HP drop (Fighter's Resolve, post-1.03.2) stacks with `Taking attacks improves attack power`. Its exact numbers are **unverified**.
- Retaliate's cooldown isn't published, so Cooldown Reduction is hand-weighted.
- Vessel slot colors come from the game's chalice table (reference/vessels.json). Check them against the in-game Relic Rites screen if something looks off.
