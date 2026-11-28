# Revenant: Holy (Wrath of Gold)

> Run 2026-11-02 with `python3 -I scripts/revenant_incant.py --build holy --min-focus 3`; re-run 2026-11-28 on the new relic DB. The new R02106 lifts the Revenant's Chalice to the top (35.1); the previous best, the Soot-Covered Urn, is unchanged at 33.9. Shared rules, sizes and sources: [revenant-incantation.md](revenant-incantation.md).
>
> **Requirements:** a `Wrath of Gold` spell relic, plus at least 3 copies of `Holy Attack Power Up` or `Improved Fundamentalist Incantations`.
>
> **Meta check:** I found no guide for this build. Wrath of Gold's holy damage type comes from base Elden Ring **(unverified in Nightreign)**.

**Workable, but the weakest focus.** It scores 35.1, against 37.8 to 42.8 for the other variants. Fextralife's Fundamentalist list doesn't include Wrath of Gold, and that page says unlisted spells aren't boosted. So the spell gets no +12% school buff, and none of your 15 Fundamentalist relics make the top loadouts. If Wrath of Gold does turn out to get that buff, this build should be rerun.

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
| Revenant's Chalice | 35.1 | 10.4 | 21.2 | 6.0 | −2.5 |
| Decrepit Revenant's Goblet | 34.0 | 19.7 | 10.8 | 9.0 | −5.5 |
| Soot-Covered Revenant's Urn | 33.9 | 16.6 | 14.3 | 6.5 | −3.5 |
| Revenant's Urn | 31.5 | 17.1 | 15.4 | 0.0 | −1.0 |
| Sacred Erdtree Grail | 30.8 | 17.1 | 14.2 | 6.0 | −6.5 |
| Forgotten Revenant's Goblet | 30.3 | 10.4 | 21.4 | 3.5 | −5.0 |
| Revenant's Goblet | 29.0 | 6.6 | 25.9 | 3.5 | −7.0 |
| Sealed Revenant's Urn | 27.4 | 5.8 | 25.6 | 0.0 | −4.0 |
| Scadutree Grail | 26.6 | 6.6 | 20.5 | 3.5 | −4.0 |
| Spirit Shelter Grail | 24.4 | 12.4 | 15.0 | 0.0 | −3.0 |

## Best: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 35.1:** damage 10.4, sustain 21.2, utility 6.0, penalties −2.5. The best-sustained holy loadout, and the lowest damage of the top three. Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01880** Grand Tranquil Scene | Throwing Daggers in possession at start of expedition *(scored 0)*; **Changes compatible armament's incantation to Wrath of Gold at start of expedition**; Poise +1 |
| Normal W | **R02106** Grand Luminous Scene | FP Restoration upon Hammer Attacks *(scored 0)*; Ultimate Art Auto Charge +3; Holy Attack Power Up +1 |
| Deep B | **R00359** Deep Polished Drizzly Scene | [Scholar] Reduced FP consumption when using Character Skill on self *(wasted on Revenant)*; Holy Attack Power Up +4 *(curse: Reduced Intelligence and Dexterity)* |
| Deep Y | **R00377** Deep Polished Luminous Scene | Holy Attack Power Up +4 *(curse: Reduced Strength and Intelligence)*; Improved Affinity Damage Negation |
| Deep G | **R00454** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)*; Improved Incantations |

- **Curses: 3.** Reduced Intelligence and Dexterity and Reduced Strength and Intelligence are near-free on a Faith caster (both lower Intelligence; neither touches Faith). Poison Buildup When Below Max HP is a real but small cost at range.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00454 (+2).
- **No Night Invader buff:** R02106 holds the white slot because the Chalice needs its `Holy Attack Power Up +1` to reach 3 focus buffs. With R00156 there instead it hand-scores 41.3 (damage 16.6) on only 2 focus buffs, outside this build's rule. If you'll accept that, it's the better loadout.

## Alternative: Decrepit Revenant's Goblet (Normal R R Y / Deep R R Y)

**Score 34.0:** damage 19.7, sustain 10.8, utility 9.0, penalties −5.5. Nearly twice the Chalice's damage, half its sustain, and more curses. Costs 4 Sovereign Sigils. **Its normal slot colors are unverified:** wiki.gg says R R Y, and Fextralife's text says R R G. Check in game.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01564** Grand Burning Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; Lightning Pots in possession at start of expedition *(scored 0)*; Holy Attack Power Up +1 |
| Normal R | **R01423** Grand Burning Scene | Dormant Power Helps Discover Sacred Seals; Wraith Calling Bell in possession at start of expedition *(scored 0)*; **Changes compatible armament's incantation to Wrath of Gold at start of expedition** |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01686** Deep Grand Burning Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Incantations +1 *(curse: Repeated Evasions Lower Damage Negation)*; Improved Godslayer Incantations *(small value on Godslayer drops)* |
| Deep R | **R01857** Deep Grand Burning Scene | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Revenant)*; Slowly restore HP for self and nearby allies when HP is low; Holy Attack Power Up +3 *(curse: Continuous HP Loss)* |
| Deep Y | **R00377** Deep Polished Luminous Scene | Holy Attack Power Up +4 *(curse: Reduced Strength and Intelligence)*; Improved Affinity Damage Negation |

- **Curses: 4.** Continuous HP Loss is the real cost. Reduced Rune Acquisition, Repeated Evasions Lower Damage Negation (only chained dodges) and Reduced Strength and Intelligence (near-free) are minor.
- **Dormant Powers:** one, **Sacred Seals** (R01423). It's on-build, so neutral.
- **`unverified_effect` flags:** none. The earlier scan flagged R01857's `[Scholar]` effect; the new scan doesn't.
- **Rally:** R01686 (+1).
- **Previous best:** the Soot-Covered Revenant's Urn loadout from the last run (R01564, R00156, R01840, R01686, R00377, R00624) still scores 33.9, now tied with a different search pick on that vessel.

## Playing it

**Loop:** cast Wrath of Gold from the Finger Seal from the first minute, and use holy seals as they drop, since `Holy Attack Power Up` covers those too. Upgrade the Finger Seal with Smithing Stones. Fire Immortal March for revives or burst.

**Trade-offs:**
- Damage or sustain, not both: the Chalice keeps sustain 21.2 but its damage is only 10.4, while the Goblet hits for 19.7 on sustain 10.8 with no max HP relic.
- The Chalice gives up the Night Invader buff to meet the 3-focus rule (see its notes).
