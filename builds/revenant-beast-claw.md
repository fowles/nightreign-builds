# Revenant: Beast Claw

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build beast --min-focus 3`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Sealed Revenant's Urn jumps to the top (40.0 → 47.6): a third `Increased Maximum HP` copy (R00851) now multiplies with R00823's and R01257's, and it takes R00531 (rally +1, `Physical Attack Up +4`) over R02075 and R00249. The Chalice rises to 43.9. My Decrepit Goblet pick swaps R01915 for R00813 and rises 38.3 → 40.1, still with 1 curse. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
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
| Sealed Revenant's Urn | 47.6 | 16.7 | 33.5 | 12.3 | −15.0 |
| Revenant's Chalice | 43.9 | 19.4 | 29.8 | 7.6 | −13.0 |
| Revenant's Goblet | 43.2 | 7.2 | 36.3 | 7.2 | −7.5 |
| Forgotten Revenant's Goblet | 43.0 | 9.0 | 38.9 | 7.3 | −12.2 |
| Decrepit Revenant's Goblet | 41.1 | 15.5 | 21.1 | 13.8 | −9.3 |
| Revenant's Urn | 41.0 | 18.2 | 18.8 | 12.5 | −8.4 |
| Soot-Covered Revenant's Urn | 40.1 | 15.5 | 20.6 | 9.8 | −5.8 |
| Scadutree Grail | 36.5 | 5.9 | 23.0 | 13.2 | −5.5 |
| Spirit Shelter Grail | 34.7 | 23.0 | 17.7 | 4.0 | −10.0 |
| Sacred Erdtree Grail | 32.8 | 15.5 | 8.2 | 12.3 | −3.3 |
| Giant's Cradle Grail | 32.4 | 6.9 | 27.4 | 5.7 | −7.5 |

Max HP stacking is what moved the table: most vessels that gained now carry two or three `Increased Maximum HP` copies (R00823, R00813, R00851, R01257). The Revenant's Urn row is unchanged.

## Best by score: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 47.6:** damage 16.7, sustain 33.5, utility 12.3, penalties −15.0. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01883** Grand Drizzly Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Endurance +3 *(scored 0)* |
| Deep G | **R00531** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Curses: 6.** Reduced Strength and Intelligence appears **twice** (duplicate; near-free on a Faith caster). Reduced Dexterity and Faith is a real cost: Faith is her casting stat. Lower Attack When Below Max HP is a real cost with 780 HP, since any chip hit turns it on. Reduced Rune Acquisition and Near Death Reduces Max HP are mild. No `Taking Damage` buildup.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00531 (+1).
- **Sustain:** three `Increased Maximum HP` copies (now multiplying), Continuous HP Recovery, low-HP regen, rally +1 and affinity negation.
- **Near tie: Revenant's Chalice (Normal B G W / Deep B Y G), 43.9** (damage 19.4, sustain 29.8, utility 7.6, penalties −13.0). R00823 / R01143 / **R01299** Grand Drizzly Scene ([Raider] Duration of Ultimate Art extended *(wasted on Revenant)*; Attack power increased for each Night Invader defeated; Vigor +2) / R00125 / R00128 / R01257. 6 curses, including Taking Damage Causes Poison Buildup on R00125. The previous Chalice pick (R00156 and R02075 in place of R01299 and R01257) still scores 41.2.

## Alternative, and my pick: Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 40.1:** damage 13.4, sustain 18.9, utility 9.7, penalties −2.0. It gives up 7.5 points to the Sealed Urn for one curse instead of six, and no `Lower Attack` or Faith loss. It is also the best 1-curse loadout that avoids `Taking Damage` buildup (`--max-curses 1`: the Sealed Urn's 40.9 carries Taking Damage Causes Rot Buildup). The search's best on this vessel is 41.1, but it carries 5 curses, including Taking Damage Causes Blood Loss Buildup (on R02115). Costs 4 Sovereign Sigils.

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
- With `--min-focus 4` the Chalice scores 41.2, but the search now spends its free slots on max HP and negation (damage 12.0, sustain 40.2) and carries 7 curses, including Taking Damage Causes Frost Buildup. More focus buffs no longer buy more damage here.
