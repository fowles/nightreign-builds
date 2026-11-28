# Revenant: Beast Claw

> Run 2026-11-02 with `python3 -I scripts/revenant_incant.py --build beast --min-focus 3`; re-run 2026-11-28 on the new relic DB. The Chalice (41.2) now edges out the Urn (41.0), the Beast Claw flags are gone, and my Goblet pick keeps its relics at 38.3. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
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
| Revenant's Chalice | 41.2 | 18.9 | 22.8 | 9.5 | −9.9 |
| Revenant's Urn | 41.0 | 18.2 | 18.8 | 12.5 | −8.4 |
| Sealed Revenant's Urn | 40.0 | 16.2 | 23.3 | 9.0 | −8.5 |
| Decrepit Revenant's Goblet | 39.1 | 15.5 | 19.8 | 13.3 | −9.5 |
| Soot-Covered Revenant's Urn | 38.6 | 15.5 | 17.9 | 10.8 | −5.6 |
| Forgotten Revenant's Goblet | 38.3 | 16.6 | 23.3 | 7.4 | −9.0 |
| Revenant's Goblet | 38.0 | 14.5 | 21.2 | 7.2 | −5.0 |
| Scadutree Grail | 35.8 | 18.4 | 11.3 | 13.6 | −7.5 |
| Spirit Shelter Grail | 34.7 | 23.0 | 17.7 | 4.0 | −10.0 |
| Sacred Erdtree Grail | 32.8 | 15.5 | 8.2 | 12.3 | −3.3 |
| Giant's Cradle Grail | 30.8 | 9.6 | 20.8 | 5.9 | −5.5 |

## Best by score: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 41.2:** damage 18.9, sustain 22.8, utility 9.5, penalties −9.9. Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01143** Grand Tranquil Scene | Taking attacks improves attack power; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Ultimate Art Auto Charge +1 |
| Normal W | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R00125** Deep Polished Drizzly Scene | [Revenant] Increased Max FP upon Ability Activation; Physical Attack Up +4 *(curse: Taking Damage Causes Poison Buildup)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |
| Deep G | **R02075** Deep Grand Tranquil Scene | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Revenant)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: Taking Damage Causes Rot Buildup)* |

- **Curses: 4.** Taking Damage Causes Poison Buildup and Taking Damage Causes Rot Buildup are the real risks, since Beast Claw's short range pulls you closer **(unverified in Nightreign)**. Reduced Vigor and Arcane costs HP on a character with only 780. Reduced Intelligence and Dexterity is near-free.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00128 (+2).
- **Near tie: Revenant's Urn (Normal B B Y / Deep B B Y), 41.0** (damage 18.2, sustain 18.8, utility 12.5, penalties −8.4). The starter vessel. It keeps R00823, R00156, R00125 and R00128, and adds **R01883** Grand Drizzly Scene ([Revenant] Strengthens family and allies when Ultimate Art is activated; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Endurance +3 *(scored 0)*) and **R00427** Deep Polished Drizzly Scene (Sleep in Vicinity Improves Attack Power +1 *(curse: Rot Buildup When Below Max HP)*; Improved Bestial Incantations). Also 4 curses, but only one `Taking Damage` buildup (Poison); the Rot curse is the `When Below Max HP` variant. The previous Urn loadout (R00353 in place of R00427) hand-scores 41.1 with the same model, but carries 5 curses with two `Taking Damage` buildups; the search's shortlist ranks the R00427 version first.

## Alternative, and my pick: Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 38.3:** damage 13.4, sustain 17.7, utility 9.2, penalties −2.0. It gives up 2.9 points and 5.5 damage for one curse instead of four, and no `Taking Damage` buildup. The search's best on this vessel is 39.1, but it carries 5 curses, including Taking Damage Causes Blood Loss Buildup (on R02115). Costs 4 Sovereign Sigils. **Its normal slot colors are unverified:** wiki.gg says R R Y, and Fextralife's text says R R G. Check in game.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01915** Grand Burning Scene | Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP; Vigor +3 |
| Normal R | **R01080** Grand Burning Scene | HP restored when using medicinal boluses, etc.; **Changes compatible armament's incantation to Beast Claw at start of expedition**; Improved Blood Loss Resistance |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00249** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks; Physical Attack Up +2 |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |
| Deep Y | **R01227** Deep Grand Luminous Scene | [Wylder] Character Skill inflicts Blood Loss *(wasted on Revenant)*; Improved Bestial Incantations; Improved Death Blight Resistance |

- **Curses: 1.** Near Death Reduces Max HP.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00249 (base).

## Playing it

**Loop:** cast Beast Claw from mid range and mix in claw hits, which share the `Physical Attack Up` buffs. Claw hits should trigger rally even if spells don't, so mixing them in keeps it working. Upgrade the Finger Seal with Smithing Stones. Fire Immortal March for revives or burst.

**Trade-offs:**
- It plays closer than the fire and lightning builds, based on how the spell works in base Elden Ring **(unverified in Nightreign)**. Her 780 HP makes that risky.
- The scoring doesn't account for enemy weaknesses or resistances.
- Highest-damage option: with `--min-focus 4` the Chalice scores 39.9 and reaches damage 25.4 with 4 `Physical Attack Up` and a Bestial buff. Its penalties (−12.2) are worse than the 3-focus Chalice's.
