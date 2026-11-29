# Revenant: Fire Incantations

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build {dragonfire,oflame} --min-focus 3`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Sealed Revenant's Urn keeps its Dragonfire loadout and rises 34.7 → 40.4, past the Chalice (37.8, unchanged), because its two `Increased Maximum HP` copies (R00823, R02165) now multiply. The O, Flame! Goblet is unchanged at 40.4. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): at range every `Taking Damage` buildup now costs −1.5, Death and Sleep included, so the top loadouts pick up R00164 (Death buildup) and R00637 (Sleep and Madness buildup). Dragonfire Sealed Urn 40.4 → 42.4, O, Flame! Goblet 40.4 → 44.0; the previous loadouts stay within 2.1 points and are still my picks. Re-run 2026-11-29 with the joint six-slot local search (greedy seeds, then the best single and two-slot swaps across both sides, scored exactly; not proven optimal): no score changed; the Dragonfire Revenant's Urn and Giant's Cradle Grail tops now hold R00402 in place of an equal-scoring R01969. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** the matching spell relic, plus at least 3 copies of `Fire Attack Power Up` or the spell's school buff.
>
> **Meta check:** I found no guide for this build. The fire damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Goal:** a spell relic puts a fire spell on the starting Finger Seal, so you have it from the first minute. wiki.gg says it changes the *secondary* incantation slot and only works on Revenant's initial Finger Seal.

**Which spell:** O, Flame! now leads on score, 44.0 against 42.4 for Dragonfire, but both top loadouts carry a lethal `Taking Damage` buildup (Sleep and Madness on R00637, Death on R00164) as well as Rot on R02165. Without those, the previous picks score 41.9 for each spell (both keep R02165's rot curse), and with 1 curse O, Flame! scores 38.6 against 37.8 for Dragonfire. You also own more O, Flame! relics (6 against 2), so it fits more vessels. Only one spell relic fits the slot, so a loadout with both takes a penalty.

| Model input | Dragonfire | O, Flame! | Note |
|---|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | same | Guess |
| Converted spell's share of casts | 0.60 | 0.60 | Guess |
| Remaining casts that are fire drops | 0.70 | 0.70 | Guess: split evenly across 4 fire schools |
| School buff | Improved Dragon Communion Incantations +12% | Improved Giants' Flame Incantations +12% | wiki.gg, Fextralife |
| Rally | 25% of the melee anchor | same | Guess. Spell triggers **unverified** |
| Incoming mix / HP budget / ally factor | physical 0.6, elements 0.1 each / 3.0 / 0.5 × 2 | same | Guess |

## Best Dragonfire by score: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 42.4:** damage 18.4, sustain 22.5, utility 6.0, penalties −4.5. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00797** Grand Drizzly Scene | [Scholar] Continuous damage inflicted on targets threaded by Ultimate Art *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to Dragonfire at start of expedition** |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep G | **R00164** Deep Polished Tranquil Scene | Fire Attack Power Up +4 *(curse: Taking Damage Causes Death Buildup)*; Improved Rot Resistance +1 |
| Deep G | **R01312** Deep Grand Tranquil Scene | Arcane increased for each great enemy defeated at a Ruin *(scored 0)*; Fire Attack Power Up +4 *(curse: Repeated Evasions Lower Damage Negation)*; Improved Sleep Resistance |
| Deep R | **R02165** Deep Grand Burning Scene | Fire Attack Power Up +3 *(curse: Reduced Intelligence and Dexterity)*; Improved Death Blight Resistance +1; Increased Maximum HP *(curse: Taking Damage Causes Rot Buildup)* |

- **Curses: 4.** **Taking Damage Causes Death Buildup** and **Taking Damage Causes Rot Buildup** are the real costs. The shared table scores both −1.5 at range; a filled Death bar is an instant kill, which the score doesn't capture. Repeated Evasions Lower Damage Negation is mild; Reduced Intelligence and Dexterity is near-free.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00797 (base).
- **Why it changed:** R00164 replaces **R00309** Deep Polished Tranquil Scene (Fire Attack Power Up +4 *(curse: Near Death Reduces Max HP)*; Improved Death Blight Resistance). Death buildup was −12 here and is −1.5 under the shared ranged rule, now cheaper than Near Death (−2). The previous loadout, with R00309, is second at 41.9 (penalties −5.0) and is the one I'd run: same damage and sustain, no Death bar. Every top-6 loadout on this vessel keeps R02165; the rest score 38.0 or less. Take the Chalice below if the rot curse bothers you too.

## Dragonfire pick: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 37.8:** damage 18.6, sustain 6.1, utility 14.0, penalties −1.0. Lots of damage and FP, little sustain. 4.1 points behind the Sealed Urn's 41.9 loadout, for 1 curse instead of 4 and no `Taking Damage` buildup. Unlocks through Revenant Remembrance 2. Unchanged by the curse table. The search's best on this vessel is now 37.9 (R00823, R00837, R00797 / R00546, **R00637** Deep Polished Luminous Scene (Fire Attack Power Up +4 *(curse: Taking Damage Causes Sleep Buildup)*; Improved Physical Damage Negation +1 *(curse: Taking Damage Causes Madness Buildup)*), **R01257** Deep Grand Tranquil Scene (Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*)), damage 10.7, sustain 31.6, utility 1.1, penalties −5.5: a 0.1-point tie for 5 curses, two of them `Taking Damage` buildups, so I keep the 1-curse loadout.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00797** Grand Drizzly Scene | [Scholar] Continuous damage inflicted on targets threaded by Ultimate Art *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to Dragonfire at start of expedition** |
| Normal G | **R00837** Grand Tranquil Scene | Improved Dragon Communion Incantations; Mind +2; Faith +3 |
| Normal W | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R00546** Deep Polished Drizzly Scene | Improved Damage Negation at Low HP; Improved Dragon Communion Incantations |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |
| Deep G | **R01312** Deep Grand Tranquil Scene | Arcane increased for each great enemy defeated at a Ruin *(scored 0)*; Fire Attack Power Up +4 *(curse: Repeated Evasions Lower Damage Negation)*; Improved Sleep Resistance |

- **Curses: 1.** Repeated Evasions Lower Damage Negation only affects chained dodges.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00797 (base).

## Dragonfire alternative: Revenant's Urn (Normal B B Y / Deep B B Y)

**Score 33.0:** damage 9.8, sustain 18.3, utility 6.0, penalties −1.0. The starter vessel, with three times the Chalice's sustain. Unchanged by the curse table, and still the best 1-curse loadout here (`--max-curses 1`). The search's best on this vessel is now 41.4 (damage 17.2, sustain 22.2, utility 6.0, penalties −4.0): R00823, R00797, R00156 / R00546, **R00402** Deep Polished Drizzly Scene ([Recluse] Improved Vigor, Endurance, and Dexterity, Reduced Intelligence and Faith *(wasted on Revenant)*; Fire Attack Power Up +3 *(curse: Poison Buildup When Below Max HP)*), and **R00637** Deep Polished Luminous Scene (Fire Attack Power Up +4 *(curse: Taking Damage Causes Sleep Buildup)*; Improved Physical Damage Negation +1 *(curse: Taking Damage Causes Madness Buildup)*) in deep Y. R00637's `Fire Attack Power Up +4` is what frees the yellow normal slot for R00156's Night Invader buff (see below). It carries 3 curses: Poison Buildup When Below Max HP, and Sleep and Madness buildup on every hit; no Dormant Powers or `unverified_effect` flags. R01969 in place of R00402 scores exactly the same (its Repeated Evasions curse also costs −1); the build file now holds R00402. A Sleep proc at the wrong time can end a run, so I'd still take the 1-curse loadout unless you rarely get hit.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00797** Grand Drizzly Scene | [Scholar] Continuous damage inflicted on targets threaded by Ultimate Art *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to Dragonfire at start of expedition** |
| Normal Y | **R00808** Grand Luminous Scene | [Revenant] Power up while fighting alongside family; Starlight Shards in possession at start of expedition; Fire Attack Power Up |
| Deep B | **R00546** Deep Polished Drizzly Scene | Improved Damage Negation at Low HP; Improved Dragon Communion Incantations |
| Deep B | **R01969** Deep Polished Drizzly Scene | [Wylder] Character Skill inflicts Blood Loss *(wasted on Revenant)*; Fire Attack Power Up +3 *(curse: Repeated Evasions Lower Damage Negation)* |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |

- **Curses: 1.** Repeated Evasions Lower Damage Negation only affects chained dodges.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00797 (base).
- **No Night Invader buff:** R00808 holds the only yellow normal slot because the Urn needs its `Fire Attack Power Up` to reach 3 focus buffs. Swapping in R00156 scores 42.2 (hand-scored, unchanged by the new rules) but leaves only 2 focus buffs, so it falls outside this build's rule. If you'll accept that, it's the better loadout.

## O, Flame! on Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 41.9 (my pick):** damage 14.8, sustain 15.8, utility 13.8, penalties −2.5. Costs 4 Sovereign Sigils. Same relics as before; the rot curse got cheaper (40.4 → 41.9). The search's best on this vessel is now 44.0 (damage 17.2, sustain 25.8, utility 6.5, penalties −5.5): **R00813** Night of the Fathom (Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies) in place of R01022, and **R00637** Deep Polished Luminous Scene (Fire Attack Power Up +4 *(curse: Taking Damage Causes Sleep Buildup)*; Improved Physical Damage Negation +1 *(curse: Taking Damage Causes Madness Buildup)*) in place of R00475. It is the highest-scoring fire loadout, but with 5 curses and three `Taking Damage` buildups (Rot, Sleep, Madness); the shared table rates Sleep and Madness −1.5 each at range, where they used to cost −10 and −4.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01022** Grand Burning Scene | [Revenant] Expend own HP to fully heal nearby allies when activating Art; Max FP increased for each Sorcerer's Rise unlocked; Fire Attack Power Up +1 |
| Normal R | **R00873** Grand Burning Scene | Improved Attack Power with 3+ Axes Equipped *(scored 0)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to O, Flame! at start of expedition** |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01263** Deep Grand Burning Scene | Max stamina increased for each great enemy defeated at a Great Encampment *(scored 0)*; Improved Giants' Flame Incantations; Improved Physical Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep R | **R02165** Deep Grand Burning Scene | Fire Attack Power Up +3 *(curse: Reduced Intelligence and Dexterity)*; Improved Death Blight Resistance +1; Increased Maximum HP *(curse: Taking Damage Causes Rot Buildup)* |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |

- **Curses: 3.** Reduced Strength and Intelligence and Reduced Intelligence and Dexterity are near-free on a Faith caster. **Taking Damage Causes Rot Buildup** is the real cost: every hit you take builds rot, and `Expend own HP` already halves your HP on every Art. At range it's survivable (−1.5 under the shared ranged rule), but this is the curse type CLAUDE.md warns about.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00873 (base).
- **Near tie without the on-hit curse (38.6):** swap R02165 for **R01937** Deep Polished Burning Scene (Improved Initial Standard Attack; Improved Giants' Flame Incantations). Damage 14.3, sustain 11.0, utility 13.8, penalties −0.5 (unchanged), and only 1 curse (Reduced Strength and Intelligence). It is the best 1-curse fire loadout (`--max-curses 1`). Take this if rot buildup worries you.

## O, Flame! alternative: Soot-Covered Revenant's Urn (Normal R Y Y / Deep R Y Y)

**Score 36.7:** damage 17.6, sustain 8.0, utility 12.6, penalties −1.5. Unchanged. More damage than the Goblet from two Giants' Flame buffs, much less sustain. The search's best on this vessel is now 39.8 (damage 19.3, sustain 12.8, utility 12.7, penalties −5.0), with R02165 and R00637 in place of R01263 and R00552: 4 curses, including Rot, Sleep and Madness buildup. The Scadutree Grail (38.5, same relics as before) also edges it on stacked max HP, but it carries R02165's Taking Damage Causes Rot Buildup, so this stays the 2-curse alternative.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00873** Grand Burning Scene | Improved Attack Power with 3+ Axes Equipped *(scored 0)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to O, Flame! at start of expedition** |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal Y | **R00808** Grand Luminous Scene | [Revenant] Power up while fighting alongside family; Starlight Shards in possession at start of expedition; Fire Attack Power Up |
| Deep R | **R01263** Deep Grand Burning Scene | Max stamina increased for each great enemy defeated at a Great Encampment *(scored 0)*; Improved Giants' Flame Incantations; Improved Physical Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |
| Deep Y | **R00552** Deep Polished Luminous Scene | Madness in Vicinity Improves Attack Power +1 *(curse: Reduced Rune Acquisition)*; Improved Giants' Flame Incantations |

- **Curses: 2.** Reduced Strength and Intelligence (near-free) and Reduced Rune Acquisition.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00873 (base).

## Playing it

**Loop:** open with the converted spell on the Finger Seal rather than hunting for a seal first. Keep the seal upgraded with Smithing Stones, and take dropped fire seals only when they clearly beat it, because the spell stays on the Finger Seal. Fire Immortal March for revives or burst.

**Trade-offs:**
- Some enemies will resist fire, and the scoring doesn't account for enemy weaknesses. wiki.gg says the spell choice depends on the target's weakness.
- The school buffs only pay out on that school. `Fire Attack Power Up` also covers fire seals from other schools.
- Highest-damage options: `--build dragonfire --min-focus 4` reaches damage 23.8 on Revenant's Chalice, at a total of 36.4, with R00637's Sleep and Madness buildup (3 curses). The next-best loadout there scores 33.9 (damage 21.6), the old total.
