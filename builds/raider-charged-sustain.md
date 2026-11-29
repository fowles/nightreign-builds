# Raider: Charged Heavy Attacks / Sustain

> Run 2026-10-31 with `scripts/raider_charged.py` (weights, coverage and fight model at the top of the script); re-run 2026-11-28 on the new relic DB. Changes: R00236 is gone, so the best pick swaps in R01060 (78.5 → 78.0), and the Soot-Covered Urn alternative is rebuilt around the new R02012 (73.7 → 75.9). Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply) and the data-tool sizes: the Forgotten Goblet stays on top but jumps to 90.4 (top score 90.7) with three max-HP copies, R00813 and R01257 replacing R00783 and R01060; the Raider's Goblet (81.6) replaces the Soot-Covered Urn as the alternative. Rules from CLAUDE.md:
> - Attack buffs stack and multiply. Weapon-class buffs each cover only their class's share of damage.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken. Max HP, negation and poise copies stack and multiply; heals count highest tier only.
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
| Forgotten Raider's Goblet | 90.7 | 17.0 | 82.8 | 5.5 | −14.5 |
| Raider's Goblet | 81.6 | 19.4 | 62.7 | 5.5 | −5.9 |
| Raider's Chalice | 79.8 | 0.0 | 83.3 | 0.5 | −4.0 |
| Raider's Urn | 77.1 | 19.0 | 64.7 | 8.0 | −14.5 |
| Scadutree Grail | 76.4 | 10.9 | 69.5 | 0.5 | −4.5 |
| Soot-Covered Raider's Urn | 76.3 | 19.4 | 62.9 | 10.0 | −16.0 |
| Spirit Shelter Grail | 72.8 | 15.8 | 59.6 | 8.0 | −10.5 |
| Decrepit Raider's Goblet | 72.4 | 34.1 | 47.0 | 7.0 | −15.6 |
| Sealed Raider's Urn | 70.6 | 21.4 | 45.8 | 8.5 | −5.1 |
| Giant's Cradle Grail | 68.0 | 25.6 | 42.4 | 10.0 | −10.0 |
| Sacred Erdtree Grail | 66.0 | 19.4 | 47.0 | 7.0 | −7.4 |

**What changed:** max-HP copies now stack and multiply, so **R00813** Night of the Fathom (Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies) pays next to R00823, and so do the max-HP lines on R00851, R00969 and R01257. Every vessel that can fit two or three max-HP copies jumped (Forgotten Goblet +12.7, Scadutree +6.9, Raider's Goblet +5.6). The previous pick (R00783 in place of R00813, R01060 in place of R01257) still scores 78.0: it carries one max-HP copy and one physical-negation copy.

The Soot-Covered Urn, last file's alternative, now tops out with R00467's `Ultimate Art Charging Impaired` and 6 curses; its previous 3-curse loadout still scores 75.9. The Forgotten Goblet row is the vessel's top score; the pick below is its #2 (90.4), with one curse fewer.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 90.4:** damage 13.8, sustain 80.1, utility 5.5, penalties −9.0. This is #2 on the vessel, 0.3 behind the top score (90.7, below), with 4 curses instead of 5, rally +2 instead of +1, and no duplicate curse.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Sustain:** three `Increased Maximum HP` copies (R00823, R00813, R01257) that now multiply, rally +2, continuous and low-HP regen, low-HP negation, affinity negation +1, the Retaliate debuff, and team flask heals.
- **Damage:** Night Invader and `Physical Attack Up +4`.
- **Curses: 4.**
  - Lower Attack When Below Max HP (−5): a real cost, since Raider is rarely at full HP. It cuts into the +4 on the same relic.
  - Reduced Strength and Intelligence (−2.5): Strength is Raider's S stat. Int is free.
  - Reduced Rune Acquisition (−1), Repeated Evasions Lower Damage Negation (−0.5, only on chained dodges).
  - No `Taking Damage` buildup, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2).
- **Top score on the vessel (90.7, 5 curses):** R00851 Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Raider)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2) in place of R01860, and R02012 Deep Grand Tranquil Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration) in place of R00162. A fourth max-HP copy and +2 attack, but rally drops to +1, `Near Death Reduces Max HP` (−4) arrives on a character who lives low, and Reduced Rune Acquisition doubles up. 0.3 points isn't worth that.
- **Low-curse versions:**
  - **84.4, 2 curses (−1.0):** R00162 / **R01060** Deep Grand Tranquil Scene ([Executor] Slowly Restore HP upon Ability Activation *(wasted on Raider)*; Sleep in Vicinity Improves Attack Power *(off-focus, 0)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)*) / R01860 on the deep side. That's the previous pick with R00813 in place of R00783. Both curses are near-free, but it gives up the `Physical Attack Up +4`.
  - **84.0, 1 curse:** the same with **R01089** Deep Grand Tranquil Scene (Improved Flask HP Restoration; Poise +3; Holy Damage Negation Up) in place of R01060. Only Repeated Evasions Lower Damage Negation remains.
  - Six points is more than the model's noise, so the 4-curse pick stands, but if Lower Attack When Below Max HP bothers you in play, these are the swaps.

**Loop:** open on a charged heavy, or hold Retaliate through the boss's string so the next one comes out charged (the deep relic then cuts that enemy's damage 13% for 13 s). Every hit landed after taking damage pays back through rally +2, and the stacked max HP, regen and low-HP negation cover the stretches where Fighter's Resolve keeps you at low HP. Night Invader kills bank the +20% for the rest of the run.

**Trade-offs:** this is the sustain end of the build. Damage is Night Invader plus one `Physical Attack Up +4`, which `Lower Attack When Below Max HP` partly cancels whenever you're hurt. R00813 replaces R00783's Strength +3, and R01257 adds a Strength curse on top. Totem Stela gets Auto Charge +3 but no duration extension.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), damage-leaning

**Score 81.6:** damage 19.4, sustain 62.7, utility 5.5, penalties −5.9. 8.8 points behind the pick, with the most damage of the top vessels: two `Physical Attack Up` (+3, +4) and Night Invader, with rally +2 and two max-HP copies. It replaces the Soot-Covered Urn as the alternative (see above).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep B | **R01437** Deep Grand Drizzly Scene | Increased rune acquisition for self and allies *(scored 0)*; Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Death Blight Resistance *(scored 0)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 3, no duplicates.** Reduced Vigor and Arcane is the real cost: Vigor is A, scored as about −5% max HP inside the eHP product (≈ −4.9; Arcane is free). Reduced Dexterity and Faith and Reduced Intelligence and Dexterity are near-free (−0.5 each). No Strength loss, no `Lower Attack When Below Max HP`.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00128 (+2).

**Loop:** the same Retaliate → charged counter rhythm, with charged heavies hitting about 10% harder than the pick's (a second `Physical Attack Up`, and no low-HP attack curse), and the Retaliate debuff and low-HP negation from R01860.

**Trade-offs:** two max-HP copies against three, and no affinity negation or regen beyond R00823's, so about 17 sustain points less. The Vigor curse shaves ~5% max HP.

**Ties on the vessel (81.6):** R00851 / R01093 / R00128 (4 curses, adds `Near Death Reduces Max HP`), and a sustain version R00162 / R01093 / R00191 (3 curses, damage 8.0, with `All Resistances Down`). R01093: [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Madness in Vicinity Improves Attack Power +1 *(curse: Reduced Dexterity and Faith)*; Holy Damage Negation Up. R00191: [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Raider)*; Increased Maximum HP *(curse: All Resistances Down)*. The listed loadout keeps the most damage and no max-HP or resistance curse beyond Vigor.

## Unknowns

- Every effect size marked "guess" in the script, especially the uptimes of the `[Raider]` attack buff and the Retaliate debuff. Raising either moves the tagged relics up.
- Whether a big HP drop (Fighter's Resolve, post-1.03.2) stacks with `Taking attacks improves attack power`. Its exact numbers are **unverified**.
- Retaliate's cooldown isn't published, so Cooldown Reduction is hand-weighted.
- Vessel slot colors come from the game's chalice table (reference/vessels.json). Check them against the in-game Relic Rites screen if something looks off.
