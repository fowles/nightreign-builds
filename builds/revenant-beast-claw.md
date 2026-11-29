# Revenant: Beast Claw

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build beast --min-focus 3`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Sealed Revenant's Urn jumps to the top (40.0 → 47.6): a third `Increased Maximum HP` copy (R00851) now multiplies with R00823's and R01257's, and it takes R00531 (rally +1, `Physical Attack Up +4`) over R02075 and R00249. The Chalice rises to 43.9. My Decrepit Goblet pick swaps R01915 for R00813 and rises 38.3 → 40.1, still with 1 curse. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the Sealed Urn stays on top but takes R01305 (rally +2, two `Taking Damage` buildups and All Resistances Down, now far cheaper at range) over R00531 (47.6 → 52.2); the Chalice rises to 50.5, and my 1-curse Decrepit Goblet pick is unchanged at 40.1. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** a `Beast Claw` spell relic, plus at least 3 copies of `Physical Attack Up` or `Improved Bestial Incantations`.
>
> **Meta check:** I found no guide for this build. The physical damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Beast Claw text:** the new scan reads the Beast Claw effect on all 6 spell relics (R00493, R01080, R01143, R01222, R01762, R01883) without an `unverified_effect` flag. The earlier scan flagged all six.

**Goal:** Beast Claw from the first minute, on the starting Finger Seal. `Physical Attack Up` also boosts her claws, so this is the one spell focus where the element buff covers both weapons.

| Model input | Value | Note |
|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | Guess |
| Beast Claw's share of casts | 0.60 | Guess |
| Remaining casts that are Bestial drops | 0.30 | Guess: Bestial seals are rarer |
| `Physical Attack Up` | +4 / 5 / 6 / 10.5 / 12% | wiki.gg, post-1.03 |
| `Improved Bestial Incantations` | +12% | wiki.gg, Fextralife |
| Rally | 25% of the melee anchor | Guess. Spell triggers **unverified** |
| Incoming mix / HP budget / ally factor | physical 0.6, elements 0.1 each / 3.0 / 0.5 × 2 | Guess |

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Sealed Revenant's Urn | 52.2 | 16.2 | 34.2 | 12.3 | −10.5 |
| Revenant's Chalice | 50.5 | 10.4 | 42.7 | 7.4 | −10.0 |
| Forgotten Revenant's Goblet | 48.7 | 8.5 | 43.4 | 7.3 | −10.5 |
| Revenant's Goblet | 46.2 | 7.2 | 36.3 | 7.2 | −4.5 |
| Revenant's Urn | 45.3 | 17.8 | 25.0 | 12.4 | −10.0 |
| Decrepit Revenant's Goblet | 43.0 | 15.0 | 24.2 | 13.8 | −10.0 |
| Soot-Covered Revenant's Urn | 40.6 | 15.2 | 28.7 | 9.8 | −13.0 |
| Spirit Shelter Grail | 39.7 | 23.0 | 17.7 | 4.0 | −5.0 |
| Giant's Cradle Grail | 38.1 | 17.8 | 22.9 | 6.4 | −9.0 |
| Scadutree Grail | 38.0 | 5.9 | 23.0 | 13.2 | −4.0 |
| Sacred Erdtree Grail | 33.7 | 17.2 | 16.7 | 7.4 | −7.5 |

The shared curse table moved every row up. Revenant now scores as ranged, so every `Taking Damage Causes X Buildup` costs −1.5 (it was −3 for Poison, Rot, Frost and Blood Loss, −4 for Madness and −10 to −12 for Sleep and Death, plus −1 per All Resistances Down copy through the old ARD-amplify term), `Lower Attack When Below Max HP` −1 (was −4), and `Ultimate Art Charging Impaired` −3 instead of disqualifying. Rows that changed relics mostly took cursed rally or `Physical Attack Up` relics they used to skip: R01305 on the Sealed Urn, R01638 (with Art Charging Impaired) on the Chalice and Decrepit Goblet. The Revenant's Goblet, Spirit Shelter and Scadutree rows keep their relics.

## Best by score: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 52.2:** damage 16.2, sustain 34.2, utility 12.3, penalties −10.5. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01883** Grand Drizzly Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Endurance +3 *(scored 0)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep G | **R01305** Deep Grand Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: All Resistances Down)*; Attack power up when facing poison-afflicted enemy +1 *(curse: Taking Damage Causes Madness Buildup)*; Physical Attack Up +3 *(curse: Taking Damage Causes Frost Buildup)* |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Curses: 7.** Lower Attack When Below Max HP, Reduced Rune Acquisition and Reduced Strength and Intelligence (R01257); All Resistances Down, **Taking Damage Causes Madness Buildup** and **Taking Damage Causes Frost Buildup** (R01305); Near Death Reduces Max HP (R00851). The two `Taking Damage` buildups on top of All Resistances Down are the real cost: every hit fills two status bars, and their resistance is lower. At range the shared table scores them −1.5 each and All Resistances Down −3. Madness also drains FP. Lower Attack When Below Max HP is −1 at range, though with 780 HP any chip hit turns it on. Reduced Strength and Intelligence is near-free on a Faith caster.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01305 (+2).
- **Sustain:** three `Increased Maximum HP` copies (multiplying), Continuous HP Recovery, low-HP regen, rally +2 and affinity negation.
- **Why it changed:** R01305 replaces **R00531** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)*). Under the old table R01305's three curses cost about −11.5 (Madness −4, Frost −3, All Resistances Down −2.5, plus −2 ARD amplify); now they cost −6, less than R00531's Faith curse (−6) plus its duplicate Strength/Intelligence curse. The previous loadout, with R00531, still scores 50.6 with 6 curses and no `Taking Damage` buildup. Take it if the buildups worry you more than losing Faith.
- **Near tie: Revenant's Chalice (Normal B G W / Deep B Y G), 50.5** (damage 10.4, sustain 42.7, utility 7.4, penalties −10.0): R00823 / **R01143** Grand Tranquil Scene (Taking attacks improves attack power; Changes compatible armament's incantation to Beast Claw at start of expedition; Ultimate Art Auto Charge +1) / **R00813** Night of the Fathom (Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies) / **R00125** Deep Polished Drizzly Scene ([Revenant] Increased Max FP upon Ability Activation; Physical Attack Up +4 *(curse: Taking Damage Causes Poison Buildup)*) / **R01638** Deep Grand Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Ultimate Art Charging Impaired)*; Physical Attack Up +3 *(curse: Taking Damage Causes Rot Buildup)*; Improved Physical Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) / R01257. 7 curses, including three `Taking Damage` buildups (Poison twice) and **Ultimate Art Charging Impaired**, which used to disqualify a relic here and now costs −3.

## Alternative, and my pick: Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 40.1:** damage 13.4, sustain 18.9, utility 9.7, penalties −2.0. It gives up 12.1 points to the Sealed Urn for one curse instead of seven, and no `Taking Damage` buildup, All Resistances Down or `Lower Attack`. It is also the best 1-curse loadout that avoids `Taking Damage` buildup (`--max-curses 1`: the Sealed Urn's 42.4, R00156 / R00823 / R01883 / R02075 / R02134 / R00249, carries Taking Damage Causes Rot Buildup on R02075). The search's best on this vessel is 43.0, but it carries 6 curses: Taking Damage Causes Blood Loss Buildup (on R02115), and Ultimate Art Charging Impaired plus Rot and Poison buildup (on R01638). Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal R | **R01080** Grand Burning Scene | HP restored when using medicinal boluses, etc.; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Improved Blood Loss Resistance |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00249** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks; Physical Attack Up +2 |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |
| Deep Y | **R01227** Deep Grand Luminous Scene | [Wylder] Character Skill inflicts Blood Loss *(wasted on Revenant)*; Improved Bestial Incantations; Improved Death Blight Resistance |

- **Curses: 1.** Near Death Reduces Max HP.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00249 (base).
- **Change from the previous pick:** R00813 replaces R01915 (Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP; Vigor +3). Its `Increased Maximum HP` now multiplies with R00851's, and it adds a team flask heal. The old loadout still scores 38.3.

## Playing it

**Loop:** cast Beast Claw from mid range and mix in claw hits, which share the `Physical Attack Up` buffs. Claw hits should trigger rally even if spells don't, so mixing them in keeps it working. Upgrade the Finger Seal with Smithing Stones. Fire Immortal March for revives or burst.

**Trade-offs:**
- It plays closer than the fire and lightning builds, based on how the spell works in base Elden Ring **(unverified in Nightreign)**. Her 780 HP makes that risky.
- The scoring doesn't account for enemy weaknesses or resistances.
- With `--min-focus 4` the Chalice scores 49.3, but the search spends its free slots on max HP and negation (damage 11.5, sustain 44.8) and carries 8 curses, including Frost, Rot and Poison `Taking Damage` buildups and Ultimate Art Charging Impaired. More focus buffs no longer buy more damage here.
