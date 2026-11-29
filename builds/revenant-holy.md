# Revenant: Holy (Wrath of Gold)

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build holy --min-focus 3`; re-run 2026-11-28 on the new relic DB. The new R02106 lifts the Revenant's Chalice to the top (35.1); the previous best, the Soot-Covered Urn, is unchanged at 33.9. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): `Ultimate Art Charging Impaired` is now −3 instead of disqualifying and Sleep and Madness buildup cost −1.5 at range, so the Soot-Covered Urn tops the table with a 7-curse loadout (39.9); my pick is now a 2-curse Chalice line that keeps Night Invader through R01086 (35.1 → 36.7), and the Decrepit Goblet alternative swaps R01857 (Continuous HP Loss, now −12) for R00175 (34.0 → 35.5). Re-run 2026-11-29 with the joint six-slot local search (greedy seeds, then the best single and two-slot swaps across both sides, scored exactly; not proven optimal): the Chalice (38.2 → 39.4), Revenant's Urn, Forgotten Goblet and Sealed Urn found better loadouts; my pick and the alternative are unchanged. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** a `Wrath of Gold` spell relic, plus at least 3 copies of `Holy Attack Power Up` or `Improved Fundamentalist Incantations`.
>
> **Meta check:** I found no guide for this build. Wrath of Gold's holy damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Workable, but the weakest focus.** It scores 39.9 at best and 36.7 for my pick, against 42.4 to 52.2 for the other variants. Fextralife's Fundamentalist list doesn't include Wrath of Gold, and that page says unlisted spells aren't boosted. So the spell gets no +12% school buff, and none of your 15 Fundamentalist relics make the top loadouts. If Wrath of Gold does turn out to get that buff, this build should be rerun.

| Model input | Value | Note |
|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | Guess |
| Wrath of Gold's share of casts | 0.60 | Guess |
| Remaining casts that are holy drops | 0.60, half of them Fundamentalist | Guess |
| `Holy Attack Power Up` | +4.5 / 5.5 / 6.5 / 10.5 / 12% | Base to +2 on wiki.gg |
| `Improved Fundamentalist Incantations` | +12%, on Fundamentalist drops only | wiki.gg, Fextralife |
| Rally | 25% of the melee anchor | Guess. Spell triggers **unverified** |
| Incoming mix / HP budget / ally factor | physical 0.6, elements 0.1 each / 3.0 / 0.5 × 2 | Guess |

You own 3 `Wrath of Gold` relics: R01423 (red), R01840 (yellow) and R01880 (green). None carry an `unverified_effect` flag. You have no blue one, so the Giant's Cradle Grail can't run this build.

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Soot-Covered Revenant's Urn | 39.9 | 18.6 | 24.8 | 6.5 | −10.0 |
| Revenant's Chalice | 39.4 | 16.1 | 29.4 | 6.0 | −12.0 |
| Decrepit Revenant's Goblet | 36.5 | 19.7 | 13.8 | 9.0 | −6.0 |
| Sacred Erdtree Grail | 35.6 | 19.2 | 18.9 | 7.5 | −10.0 |
| Revenant's Urn | 34.9 | 18.6 | 25.7 | 0.0 | −9.5 |
| Forgotten Revenant's Goblet | 34.0 | 8.5 | 30.5 | 6.5 | −11.5 |
| Revenant's Goblet | 30.5 | 6.6 | 25.9 | 3.5 | −5.5 |
| Sealed Revenant's Urn | 28.1 | 13.2 | 17.9 | 0.0 | −3.0 |
| Scadutree Grail | 28.1 | 6.6 | 20.5 | 3.5 | −2.5 |
| Spirit Shelter Grail | 25.0 | 14.4 | 20.6 | 0.0 | −10.0 |

Every row changed relics. The holy buff relics you own carry a lot of on-hit curses, and the shared ranged rule makes them cheap: R01228 (Madness), R01259 (Madness, Frost, Ultimate Art Charging Impaired), R00175 (Sleep), R01086 and R01259 (Ultimate Art Charging Impaired, which disqualified a relic here before) now fill most top loadouts. With `--max-curses 3` the order is Chalice 37.3, Soot-Covered Urn 35.4, Decrepit Goblet 34.8; that Chalice is my pick with **R00342** Deep Polished Tranquil Scene (Improved Physical Damage Negation +2 *(curse: Reduced Flask HP Restoration)*; Holy Attack Power Up +2) in place of R01429, +0.6 for a third curse that costs −3.

## Best by score: Soot-Covered Revenant's Urn (Normal R Y Y / Deep R Y Y)

**Score 39.9:** damage 18.6, sustain 24.8, utility 6.5, penalties −10.0. Costs 4 Sovereign Sigils. I wouldn't run it; it's here because it tops the table.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal Y | **R01840** Grand Luminous Scene | [Revenant] Trigger ghostflame explosion during Ultimate Art activation; **Changes compatible armament's incantation to Wrath of Gold at start of expedition**; Improved Blood Loss Resistance |
| Deep R | **R00175** Deep Polished Burning Scene | Slowly restore HP for self and nearby allies when HP is low; Holy Attack Power Up +3 *(curse: Taking Damage Causes Sleep Buildup)* |
| Deep Y | **R01228** Deep Grand Luminous Scene | Holy Attack Power Up +4 *(curse: Reduced Strength and Intelligence)*; Improved Lightning Damage Negation +2 *(curse: Reduced Intelligence and Dexterity)*; Improved Physical Damage Negation +1 *(curse: Taking Damage Causes Madness Buildup)* |
| Deep Y | **R01259** Deep Grand Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Ultimate Art Charging Impaired)*; Holy Attack Power Up +4 *(curse: Taking Damage Causes Madness Buildup)*; Improved Fire Damage Negation +1 *(curse: Taking Damage Causes Frost Buildup)* |

- **Curses: 7.** Taking Damage Causes Sleep Buildup (R00175); Reduced Strength and Intelligence, Reduced Intelligence and Dexterity and Taking Damage Causes Madness Buildup (R01228); Ultimate Art Charging Impaired, Taking Damage Causes Madness Buildup **again** and Taking Damage Causes Frost Buildup (R01259). Four `Taking Damage` buildups, Madness doubled, so every hit fills three bars. Ultimate Art Charging Impaired costs −3 (−15% Art gauge gain). The two stat curses are near-free.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01259 (+2).

## My pick: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 36.7:** damage 16.1, sustain 18.1, utility 6.0, penalties −3.5. Only 2 curses, no `Taking Damage` buildup, and it keeps the Night Invader buff. Not the build file's Chalice loadout (that one is below). Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01880** Grand Tranquil Scene | Throwing Daggers in possession at start of expedition *(scored 0)*; **Changes compatible armament's incantation to Wrath of Gold at start of expedition**; Poise +1 |
| Normal W | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R01086** Deep Grand Drizzly Scene | Max FP Up with 3+ Staves Equipped *(scored 0)*; Flask Also Heals Allies; Holy Attack Power Up +3 *(curse: Ultimate Art Charging Impaired)* |
| Deep Y | **R00377** Deep Polished Luminous Scene | Holy Attack Power Up +4 *(curse: Reduced Strength and Intelligence)*; Improved Affinity Damage Negation |
| Deep G | **R01429** Deep Grand Tranquil Scene | [Wylder] Character Skill inflicts Blood Loss *(wasted on Revenant)*; Holy Attack Power Up +2; Lightning Damage Negation Up |

- **Curses: 2.** Ultimate Art Charging Impaired (−3: −15% Art gauge gain, so Immortal March comes a little later) and Reduced Strength and Intelligence (near-free on a Faith caster).
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** none. Rally is only scored at 25% here (claw hits), so the loadout gives it up for three holy buffs plus Night Invader.
- **Why it changed:** `Ultimate Art Charging Impaired` used to disqualify a relic on Revenant. At −3, R01086's `Holy Attack Power Up +3` meets the 3-focus rule in a deep slot, which frees the white slot for R00156. The previous loadout (R00823, R01880, **R02106** Grand Luminous Scene (FP Restoration upon Hammer Attacks *(scored 0)*; Ultimate Art Auto Charge +3; Holy Attack Power Up +1) / **R00359** Deep Polished Drizzly Scene ([Scholar] Reduced FP consumption when using Character Skill on self *(wasted on Revenant)*; Holy Attack Power Up +4 *(curse: Reduced Intelligence and Dexterity)*), R00377, **R00454** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)*; Improved Incantations)) now scores 35.6 (damage 10.4, sustain 21.2, utility 6.0, penalties −2.0): 3 curses, rally +2, full Art gauge gain. Take it if you lean on Immortal March.
- **Build file's Chalice (39.4):** damage 16.1, sustain 29.4, utility 6.0, penalties −12.0. Same normal side as my pick (R00823, R01880, R00156) and R01086, with **R01259** Deep Grand Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Ultimate Art Charging Impaired)*; Holy Attack Power Up +4 *(curse: Taking Damage Causes Madness Buildup)*; Improved Fire Damage Negation +1 *(curse: Taking Damage Causes Frost Buildup)*) and **R00342** Deep Polished Tranquil Scene (Improved Physical Damage Negation +2 *(curse: Reduced Flask HP Restoration)*; Holy Attack Power Up +2) in place of R00377 and R01429. It adds rally +2 and 11 points of sustain, but carries 5 curses: Ultimate Art Charging Impaired twice (−3 each; whether two copies slow the gauge further is unverified), Madness and Frost buildup on every hit (−1.5 each) and Reduced Flask HP Restoration (−3). No Dormant Powers, no `unverified_effect` flags. The joint six-slot search found it (the old split search topped out at 38.2 here); I'd still take the 2-curse line over two `Taking Damage` buildups.

## Alternative: Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 35.5:** damage 19.7, sustain 10.8, utility 9.0, penalties −4.0. More damage than the Chalice, less sustain, and a Sleep curse. Costs 4 Sovereign Sigils. **Its normal slot colors are unverified:** wiki.gg says R R Y, and Fextralife's text says R R G. Check in game.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01423** Grand Burning Scene | Dormant Power Helps Discover Sacred Seals; Wraith Calling Bell in possession at start of expedition *(scored 0)*; **Changes compatible armament's incantation to Wrath of Gold at start of expedition** |
| Normal R | **R01564** Grand Burning Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; Lightning Pots in possession at start of expedition *(scored 0)*; Holy Attack Power Up +1 |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00175** Deep Polished Burning Scene | Slowly restore HP for self and nearby allies when HP is low; Holy Attack Power Up +3 *(curse: Taking Damage Causes Sleep Buildup)* |
| Deep R | **R01686** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Incantations +1 *(curse: Repeated Evasions Lower Damage Negation)*; Improved Godslayer Incantations *(small value on Godslayer drops)* |
| Deep Y | **R00377** Deep Polished Luminous Scene | Holy Attack Power Up +4 *(curse: Reduced Strength and Intelligence)*; Improved Affinity Damage Negation |

- **Curses: 4.** **Taking Damage Causes Sleep Buildup** is the real cost (−1.5 at range, but a Sleep proc leaves you open). Reduced Rune Acquisition, Repeated Evasions Lower Damage Negation (only chained dodges) and Reduced Strength and Intelligence (near-free) are minor.
- **Dormant Powers:** one, **Sacred Seals** (R01423). It's on-build, so neutral.
- **`unverified_effect` flags:** none.
- **Rally:** R01686 (+1).
- **Why it changed:** R00175 replaces **R01857** Deep Grand Burning Scene ([Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Revenant)*; Slowly restore HP for self and nearby allies when HP is low; Holy Attack Power Up +3 *(curse: Continuous HP Loss)*). Continuous HP Loss was −3 here; the shared rule makes it −12 on a loadout with no continuous HP recovery, so the previous loadout drops to 25.0. The build file's Goblet (36.5, 6 curses) adds R01228 in place of R00377, bringing Madness buildup.
- **Previous Soot-Covered pick:** R01564, R00156, R01840 / R01686, R00377, R00624 still scores 33.9 with no `Taking Damage` buildup.

## Playing it

**Loop:** cast Wrath of Gold from the Finger Seal from the first minute, and use holy seals as they drop, since `Holy Attack Power Up` covers those too. Upgrade the Finger Seal with Smithing Stones. Fire Immortal March for revives or burst; with my pick it charges about 15% slower.

**Trade-offs:**
- Damage or sustain, not both: the previous Chalice loadout keeps sustain 21.2 but its damage is only 10.4, while the Goblet hits for 19.7 on sustain 10.8 with no max HP relic. My pick sits between (16.1 / 18.1).
- The cleanest holy loadouts trade something: my pick gives up rally and some Art gauge, the previous Chalice gives up Night Invader, and everything that scores higher carries `Taking Damage` buildups.
