# Raider: Charged Heavy Attacks / Sustain

> Run 2026-10-31 with `scripts/raider_charged.py` (weights, coverage and fight model at the top of the script); re-run 2026-11-28 on the new relic DB. Changes: R00236 is gone, so the best pick swaps in R01060 (78.5 → 78.0), and the Soot-Covered Urn alternative is rebuilt around the new R02012 (73.7 → 75.9). Rules from CLAUDE.md:
> - Attack buffs stack and multiply. Weapon-class buffs each cover only their class's share of damage.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken.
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
| Forgotten Raider's Goblet | 78.0 | 11.0 | 63.0 | 5.0 | −1.0 |
| Raider's Goblet | 76.0 | 8.0 | 64.0 | 5.0 | −1.0 |
| Soot-Covered Raider's Urn | 75.9 | 13.0 | 57.4 | 10.0 | −4.5 |
| Raider's Chalice | 75.9 | 8.0 | 63.4 | 5.5 | −1.0 |
| Raider's Urn | 74.4 | 21.4 | 56.5 | 8.0 | −11.5 |
| Spirit Shelter Grail | 72.8 | 15.8 | 59.6 | 8.0 | −10.5 |
| Decrepit Raider's Goblet | 72.4 | 34.1 | 47.0 | 7.0 | −15.6 |
| Sealed Raider's Urn | 70.6 | 21.4 | 45.8 | 8.5 | −5.1 |
| Scadutree Grail | 69.5 | 8.0 | 56.5 | 5.5 | −0.5 |
| Giant's Cradle Grail | 68.0 | 25.6 | 42.4 | 10.0 | −10.0 |
| Sacred Erdtree Grail | 65.7 | 22.4 | 43.8 | 7.0 | −7.5 |

The Soot-Covered Urn row shows the 3-curse loadout presented below. Two 2-curse variants tie it at 75.9 (sustain 54.4), and a damage swap scores 75.8 (damage 19.4); both are under the alternative.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 78.0:** damage 11.0, sustain 63.0, utility 5.0, penalties −1.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00783** Grand Burning Scene | [Duchess] Improved Vigor and Strength, Reduced Mind *(wasted on Raider)*; Vigor +3; Strength +3 |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep G | **R01060** Deep Grand Tranquil Scene | [Executor] Slowly Restore HP upon Ability Activation *(wasted on Raider)*; Sleep in Vicinity Improves Attack Power *(off-focus, 0)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |
| Deep W | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Curses: 2, both near-free.** Reduced Intelligence and Dexterity: Int is D, Dex is C. Repeated Evasions Lower Damage Negation: only chained dodges trigger it, and Raider tanks more than he rolls.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2).
- R01060 is here only for `Improved Physical Damage Negation +1`; its other two effects do nothing on Raider. It replaces R00236 (same negation plus `Items confer effect to all nearby allies`), which is no longer in the inventory.
- Near-ties (within 0.6): swap R01060 for **R01089** Deep Grand Tranquil Scene (Improved Flask HP Restoration; Poise +3; Holy Damage Negation Up) for 77.8 with only **1 curse**, trading physical negation for flask healing, poise and holy negation. Or swap R00783 for **R00312** Polished Burning Scene (Taking attacks improves attack power; Vigor +3) or **R01314** Grand Burning Scene (evergaol attack power; Determination skill swap; Vigor +3). R00312 is the more on-theme pick: it gives up Strength +3 for a conditional attack buff that Raider's tanking keeps active.

**Loop:** open on a charged heavy, or hold Retaliate through the boss's string so the next one comes out charged (the deep relic then cuts that enemy's damage 13% for 13 s). Every hit landed after taking damage pays back through rally +2, and the low-HP regen and negation cover the stretches where Fighter's Resolve keeps you at low HP. Night Invader kills bank the +20% for the rest of the run.

**Trade-offs:** this is the sustain end of the build. It carries only 11 damage points and no `Physical Attack Up`, so charged heavies hit at base strength plus Night Invaders. Totem Stela gets Auto Charge +3 but no duration extension.

## Alternative: Soot-Covered Raider's Urn (Normal B B G / Deep B B G), Retaliate-leaning

**Score 75.9:** damage 13.0, sustain 57.4, utility 10.0, penalties −4.5. That is 2.1 points behind on total, with a bit more damage (one `Physical Attack Up +3`, Night Invader, the `[Raider]` Ultimate Art extension), twice the utility (Character Skill Cooldown Reduction +3, Auto Charge +2), and more Retaliate uptime. The old damage-heavy version (three `Physical Attack Up`) now trails it; its damage swap is listed below.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended; Attack power increased for each Night Invader defeated; Vigor +2 |
| Normal G | **R00890** Grand Tranquil Scene | HP Restoration upon Greataxe Attacks; Character Skill Cooldown Reduction +3; Ultimate Art Auto Charge +2 |
| Deep B | **R01437** Deep Grand Drizzly Scene | Increased rune acquisition for self and allies *(scored 0)*; Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Death Blight Resistance *(scored 0)* |
| Deep B | **R01951** Deep Polished Drizzly Scene | Max HP Up with 3+ Greatshields Equipped *(off-build, 0)*; Improved Physical Damage Negation +2 *(curse: Reduced Flask HP Restoration)* |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |

- **Curses: 3, no duplicates.** Reduced Dexterity and Faith: near-free. Reduced Flask HP Restoration is the real cost (scored −3); R02012's `Improved Flask HP Restoration` partly offsets it. Reduced Rune Acquisition: mild (−1). No Strength loss.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R02012 (+1).
- **2-curse ties (75.9, sustain 54.4):** swap R01951 for **R02041** Deep Grand Drizzly Scene ([Recluse] Improved Vigor, Endurance, and Dexterity, Reduced Intelligence and Faith *(wasted on Raider)*; Flask Also Heals Allies; Critical Hit Boosts Stamina Recovery Speed *(stamina, 0)*) or **R01683** Deep Grand Drizzly Scene (HP Restoration upon Whip Attacks *(off-build, 0)*; Ironjar Aromatic in possession at start of expedition; Flask Also Heals Allies). Both drop the flask curse and the physical negation and add a team flask heal.
- **Damage swap (75.8, 3 curses):** swap R01951 for **R00545** Deep Polished Drizzly Scene (Opaline Hardtear in possession at start of expedition *(scored 0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*). Damage rises to 19.4 and sustain drops to 50.4. It trades the physical negation for a second `Physical Attack Up` and a flask-timing curse.

**Loop:** the same Retaliate → charged counter rhythm, with Character Skill Cooldown Reduction +3 for more of it, and every Retaliate hit cuts the enemy's attack (R02012). Greataxe hits heal a little on top of rally. Totem Stela runs 30 s with Auto Charge +2, so allies get +15% physical more often.

**Trade-offs:** it commits to Greataxes: `HP Restoration upon Greataxe Attacks` is wasted if you switch to a Colossal Weapon. It gives up rally +2 for +1 and loses the low-HP negation (R01860) and the Strength +3 (R00783) of the top pick, and the flask curse makes flasks heal less.

## Unknowns

- Every effect size marked "guess" in the script, especially the uptimes of the `[Raider]` attack buff and the Retaliate debuff. Raising either moves the tagged relics up.
- Whether a big HP drop (Fighter's Resolve, post-1.03.2) stacks with `Taking attacks improves attack power`. Its exact numbers are **unverified**.
- Retaliate's cooldown isn't published, so Cooldown Reduction is hand-weighted.
- Vessel slot colors come from wiki.gg. Check them against the in-game Relic Rites screen.
