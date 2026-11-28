# Revenant: Lightning Spear

> Run 2026-11-02 with `python3 -I scripts/revenant_incant.py --build lightning --min-focus 3`; re-run 2026-11-28 on the new relic DB. The new R02009 (Improved Incantations plus a Dragon Cult buff) lifts the Sealed Revenant's Urn to the top (42.8) and the Chalice to 40.6; the Urn is unchanged at 37.6. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** a `Lightning Spear` spell relic, plus at least 3 copies of `Lightning Attack Power Up` or `Improved Dragon Cult Incantations`.
>
> **Meta check:** I found no guide for this build. The lightning damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Goal:** a ranged Lightning Spear from the first minute, on the starting Finger Seal. You own only 3 spell relics, in blue and green, so only 7 of the 11 vessels can carry one.

| Model input | Value | Note |
|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | Guess |
| Lightning Spear's share of casts | 0.60 | Guess |
| Remaining casts that are Dragon Cult drops | 0.50 | Guess |
| `Lightning Attack Power Up` | +4.5 / 5.5 / 6.5 / 10.5 / 12% | Base to +2 on wiki.gg |
| `Improved Dragon Cult Incantations` | +12% | wiki.gg, Fextralife |
| Rally | 25% of the melee anchor | Guess. Spell triggers **unverified** |
| Incoming mix / HP budget / ally factor | physical 0.6, elements 0.1 each / 3.0 / 0.5 × 2 | Guess |

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Sealed Revenant's Urn | 42.8 | 18.3 | 19.4 | 9.6 | −4.5 |
| Revenant's Chalice | 40.6 | 18.3 | 19.6 | 8.1 | −5.5 |
| Revenant's Urn | 37.6 | 15.9 | 19.6 | 7.5 | −5.5 |
| Revenant's Goblet | 36.5 | 24.7 | 8.6 | 8.7 | −5.5 |
| Forgotten Revenant's Goblet | 35.5 | 28.9 | 1.2 | 9.0 | −3.5 |
| Spirit Shelter Grail | 31.5 | 20.0 | 6.7 | 6.3 | −1.5 |
| Giant's Cradle Grail | 30.4 | 15.9 | 14.4 | 1.5 | −1.5 |

Soot-Covered Urn, Decrepit Goblet, Scadutree Grail and Sacred Erdtree Grail have no blue or green normal slot, so they can't carry a Lightning Spear relic.

## Best: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 42.8:** damage 18.3, sustain 19.4, utility 9.6, penalties −4.5. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00767** Grand Drizzly Scene | FP Restoration upon Hammer Attacks *(scored 0)*; **Changes compatible armament's incantation to Lightning Spear at start of expedition**; Endurance +1 *(scored 0)* |
| Deep G | **R02009** Deep Grand Tranquil Scene | [Recluse] Collect Affinity Residues to Negate Affinity *(wasted on Revenant)*; Improved Incantations; Improved Dragon Cult Incantations |
| Deep G | **R01961** Deep Polished Tranquil Scene | [Revenant] Increased Max FP upon Ability Activation; Lightning Attack Power Up +2 |
| Deep R | **R00923** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Taking Damage Causes Rot Buildup)*; Lightning Attack Power Up +4 *(curse: Poison Buildup When Below Max HP)*; Fire Damage Negation Up |

- **Curses: 2,** both on R00923. **Taking Damage Causes Rot Buildup** is the real cost: every hit you take builds rot. At range you take fewer hits, which is why it still tops the table, but it's the curse type CLAUDE.md warns about. Poison Buildup When Below Max HP is a small cost at range.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00923 (+2).
- **Ties and swaps:** R01399 (below) in place of R01961 also scores 42.8. A curse-free version that swaps R00923 for **R01046** Deep Grand Burning Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies *(wasted on Revenant)*; Improved Glintstone and Gravity Stone Damage +1 *(scored 0)*; Improved Dragon Cult Incantations) scores 39.3, but it has no rally.

## Alternative: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 40.6:** damage 18.3, sustain 19.6, utility 8.1, penalties −5.5. The same damage and sustain with no `Taking Damage` curse. Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01291** Grand Tranquil Scene | [Duchess] Become difficult to spot and silence footsteps after landing critical from behind *(wasted on Revenant)*; Increased rune acquisition for self and allies; **Changes compatible armament's incantation to Lightning Spear at start of expedition** |
| Normal W | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R01411** Deep Grand Drizzly Scene | Reduced FP Consumption; Improved Affinity Damage Negation; Lightning Attack Power Up +2 |
| Deep Y | **R01316** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Poison Buildup When Below Max HP)*; Lightning Attack Power Up +4 *(curse: Lower Attack When Below Max HP)* |
| Deep G | **R02009** Deep Grand Tranquil Scene | [Recluse] Collect Affinity Residues to Negate Affinity *(wasted on Revenant)*; Improved Incantations; Improved Dragon Cult Incantations |

- **Curses: 2,** both on R01316. `Lower Attack When Below Max HP` is the real cost: don't add `Expend own HP` to this loadout, since it would keep you below max.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01316 (+1).
- **Previous pick (39.4):** R01399 Deep Grand Tranquil Scene ([Revenant] Increased Max FP upon Ability Activation; Improved Madness Resistance +1; Lightning Attack Power Up +2) in the deep G slot instead of R02009. It keeps the Max FP effect but loses the Dragon Cult buff and `Improved Incantations`.

## Starter-vessel option: Revenant's Urn (Normal B B Y / Deep B B Y)

**Score 37.6:** damage 15.9, sustain 19.6, utility 7.5, penalties −5.5. The starter vessel, if you haven't unlocked the Sealed Urn or the Chalice yet. Same relics as the previous run.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00767** Grand Drizzly Scene | FP Restoration upon Hammer Attacks *(scored 0)*; **Changes compatible armament's incantation to Lightning Spear at start of expedition**; Endurance +1 *(scored 0)* |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R01411** Deep Grand Drizzly Scene | Reduced FP Consumption; Improved Affinity Damage Negation; Lightning Attack Power Up +2 |
| Deep B | **R00949** Deep Grand Drizzly Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Revenant)*; Improved Dragon Cult Incantations; Fire Attack Power Up +2 *(off-focus, small value on fire drops)* |
| Deep Y | **R01316** Deep Grand Luminous Scene | [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Poison Buildup When Below Max HP)*; Lightning Attack Power Up +4 *(curse: Lower Attack When Below Max HP)* |

- **Curses: 2,** both on R01316.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01316 (+1).

## Playing it

**Loop:** throw Lightning Spear from range from the first minute, using claws to help raise ghosts. Clearing camps builds FP through R01961 on the Sealed Urn (the Chalice has no Max FP effect). Upgrade the Finger Seal with Smithing Stones, and take dropped seals only when they clearly beat it. Fire Immortal March for revives or burst.

**Trade-offs:**
- It's the best-suited focus for staying at range, based on how the spell works in base Elden Ring **(unverified in Nightreign)**.
- The Sealed Urn relies on R00923, whose `Taking Damage Causes Rot Buildup` punishes every hit. The Chalice and the Urn rely on R01316, whose `Lower Attack` curse cuts damage whenever you're hurt. Keep HP topped up, and treat damage figures as optimistic if you often fight hurt.
- Highest-damage option: `--build lightning --min-focus 4` reaches damage 28.9 on the Forgotten Revenant's Goblet, at a total of 35.5, with almost no sustain (1.2). The 3-focus search already lands on the same loadout.
