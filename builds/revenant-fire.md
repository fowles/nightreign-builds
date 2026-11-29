# Revenant: Fire Incantations

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build {dragonfire,oflame} --min-focus 3`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Sealed Revenant's Urn keeps its Dragonfire loadout and rises 34.7 → 40.4, past the Chalice (37.8, unchanged), because its two `Increased Maximum HP` copies (R00823, R02165) now multiply. The O, Flame! Goblet is unchanged at 40.4. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** the matching spell relic, plus at least 3 copies of `Fire Attack Power Up` or the spell's school buff.
>
> **Meta check:** I found no guide for this build. The fire damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Goal:** a spell relic puts a fire spell on the starting Finger Seal, so you have it from the first minute. wiki.gg says it changes the *secondary* incantation slot and only works on Revenant's initial Finger Seal.

**Which spell:** the two now tie at the top, 40.4 each, both with a `Taking Damage Causes Rot Buildup` curse on R02165. Without it, O, Flame! scores 38.6 with 1 curse against 37.8 with 1 curse for Dragonfire. You also own more O, Flame! relics (6 against 2), so it fits more vessels. Only one spell relic fits the slot, so a loadout with both takes a penalty.

| Model input | Dragonfire | O, Flame! | Note |
|---|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | same | Guess |
| Converted spell's share of casts | 0.60 | 0.60 | Guess |
| Remaining casts that are fire drops | 0.70 | 0.70 | Guess: split evenly across 4 fire schools |
| School buff | Improved Dragon Communion Incantations +12% | Improved Giants' Flame Incantations +12% | wiki.gg, Fextralife |
| Rally | 25% of the melee anchor | same | Guess. Spell triggers **unverified** |
| Incoming mix / HP budget / ally factor | physical 0.6, elements 0.1 each / 3.0 / 0.5 × 2 | same | Guess |

## Best Dragonfire by score: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 40.4:** damage 18.4, sustain 22.5, utility 6.0, penalties −6.5. Costs 4 Sovereign Sigils. Same relics as the previous run; only the score moved (34.7 → 40.4).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00797** Grand Drizzly Scene | [Scholar] Continuous damage inflicted on targets threaded by Ultimate Art *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to Dragonfire at start of expedition** |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep G | **R00309** Deep Polished Tranquil Scene | Fire Attack Power Up +4 *(curse: Near Death Reduces Max HP)*; Improved Death Blight Resistance |
| Deep G | **R01312** Deep Grand Tranquil Scene | Arcane increased for each great enemy defeated at a Ruin *(scored 0)*; Fire Attack Power Up +4 *(curse: Repeated Evasions Lower Damage Negation)*; Improved Sleep Resistance |
| Deep R | **R02165** Deep Grand Burning Scene | Fire Attack Power Up +3 *(curse: Reduced Intelligence and Dexterity)*; Improved Death Blight Resistance +1; Increased Maximum HP *(curse: Taking Damage Causes Rot Buildup)* |

- **Curses: 4.** **Taking Damage Causes Rot Buildup** is the real cost (see the O, Flame! Goblet below). Near Death Reduces Max HP and Repeated Evasions Lower Damage Negation are mild; Reduced Intelligence and Dexterity is near-free.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00797 (base).
- Every other top-6 loadout on this vessel keeps the same deep side, R02165 included, and scores 36.0 or less. I'd take the Chalice below unless the rot curse doesn't bother you.

## Dragonfire pick: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 37.8:** damage 18.6, sustain 6.1, utility 14.0, penalties −1.0. Lots of damage and FP, little sustain. 2.6 points behind the Sealed Urn, for 1 curse instead of 4 and no `Taking Damage` buildup. Unlocks through Revenant Remembrance 2. Unchanged by the stacking rule: it carries one negation effect and no max HP.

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

**Score 33.0:** damage 9.8, sustain 18.3, utility 6.0, penalties −1.0. The starter vessel, with three times the Chalice's sustain. The search's best here now scores 33.03 by swapping R01969 and R00475 for **R00969** Deep Grand Drizzly Scene ([Duchess] Use Character Skill for Brief Invulnerability *(wasted on Revenant)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)*) and **R01288** Deep Grand Luminous Scene (FP Restoration upon Halberd Attacks *(scored 0)*; Crimsonspill Crystal Tear in possession at start of expedition; Fire Attack Power Up +2). That's a tie on score with 2 curses, one of them a `Taking Damage` buildup, so I keep the 1-curse loadout below. The Soot-Covered Revenant's Urn (33.5) scores a little higher, but it isn't a starter vessel.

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

**Score 40.4:** damage 14.8, sustain 15.8, utility 13.8, penalties −4.0. Tied with the Dragonfire Sealed Urn for the highest-scoring fire loadout, and unchanged by the new rules. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01022** Grand Burning Scene | [Revenant] Expend own HP to fully heal nearby allies when activating Art; Max FP increased for each Sorcerer's Rise unlocked; Fire Attack Power Up +1 |
| Normal R | **R00873** Grand Burning Scene | Improved Attack Power with 3+ Axes Equipped *(scored 0)*; Partial HP Restoration upon Post-Damage Attacks; **Changes compatible armament's incantation to O, Flame! at start of expedition** |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01263** Deep Grand Burning Scene | Max stamina increased for each great enemy defeated at a Great Encampment *(scored 0)*; Improved Giants' Flame Incantations; Improved Physical Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep R | **R02165** Deep Grand Burning Scene | Fire Attack Power Up +3 *(curse: Reduced Intelligence and Dexterity)*; Improved Death Blight Resistance +1; Increased Maximum HP *(curse: Taking Damage Causes Rot Buildup)* |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |

- **Curses: 3.** Reduced Strength and Intelligence and Reduced Intelligence and Dexterity are near-free on a Faith caster. **Taking Damage Causes Rot Buildup** is the real cost: every hit you take builds rot, and `Expend own HP` already halves your HP on every Art. At range it's survivable, but this is the curse type CLAUDE.md warns about.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00873 (base).
- **Near tie without the on-hit curse (38.6):** swap R02165 for **R01937** Deep Polished Burning Scene (Improved Initial Standard Attack; Improved Giants' Flame Incantations). Damage 14.3, sustain 11.0, utility 13.8, penalties −0.5 (unchanged), and only 1 curse (Reduced Strength and Intelligence). Take this if rot buildup worries you. The previous pick (R01250 in that slot, 38.2) still works too.

## O, Flame! alternative: Soot-Covered Revenant's Urn (Normal R Y Y / Deep R Y Y)

**Score 36.7:** damage 17.6, sustain 8.0, utility 12.6, penalties −1.5. Unchanged. More damage than the Goblet from two Giants' Flame buffs, much less sustain. The Scadutree Grail now edges it at 37.0 (damage 8.1, sustain 26.4) on stacked max HP, but all of its top 6 loadouts carry R02165's Taking Damage Causes Rot Buildup, so this stays the 2-curse alternative.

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
- Highest-damage options: `--build dragonfire --min-focus 4` reaches damage 21.4 on Revenant's Chalice, at a total of 33.9 (unchanged).
