# Undertaker: Successive Attacks / Survivability, Twinblade

> Twinblade variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon twinblade`; re-run 2026-11-28 on the new relic DB, then again 2026-11-28 with defensive stacking (negation, poise and max HP copies now multiply), the data tool's effect sizes and the game's own vessel colors. The game gives the Sealed Urn a **G G B** normal row, so its loadout is the one formerly listed under Fextralife's colors (R01101 in place of R01299), 71.0 (was 72.0). Stacking max HP lifts the starter Urn's top to 71.9 with a 4-curse loadout, and the Chalice to 70.2. The Sealed Urn stays the pick. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table. Re-scored 2026-11-29 after the shared curse table (melee/ranged split) and the stacking rally +1/+2 pair: every vessel's top loadout and total is unchanged (none of their curses moved); the starter Urn's run-it loadout is now a rally +1/+2 pair with R02012, 69.7 with 2 curses (was R02059, 69.0).
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), and a **Twinblades Dormant Power**. The Dormant Power is there because twinblades aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. The `[Undertaker]` Dex swap is allowed but not required. At +12% on twinblade hits (guess) against its −3.2 stat cost, no loadout takes it.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: twinblade / starting hammer | 0.5 / 0.2 | Guess. Hammer until a twinblade drops |
> | Dex swap | +12% on twinblade hits, −3.2 stat cost | Guessed (Str/Dex twinblades) |
> | Twinblades Dormant Power | 0 (required) | Owned: R00222, R02123 (deep Blue); R00541, R02109, R02144 (deep Red); R01464 (deep Green) |
> | Hammers Dormant Power | −1 | Would dilute the twinblade drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Undertaker's Urn | 71.9 | 23.9 | 53.0 | 4.0 | −9.0 | 4 |
| Sealed Undertaker's Urn | **71.0** | 17.0 | 50.5 | 4.0 | −0.5 | 1 |
| Undertaker's Chalice | 70.2 | 29.3 | 53.0 | 4.0 | −16.2 | 5 |
| Spirit Shelter Grail | 62.7 | 23.9 | 40.8 | 10.0 | −12.0 | 5 |

The starter Urn now has the top total, 0.9 above the Sealed Urn, but it gets there with 4 curses, including `Lower Attack When Below Max HP` (below), so the Sealed Urn stays the pick. For comparison, the single-hammer build scores 80.4 on the Sealed Urn. Twinblades cost 9.4 points, mostly from the Dormant Power taking the deep Red slot that holds R00851's stacking `Increased Maximum HP` on the hammer build.

## Best: Sealed Undertaker's Urn (Normal G G B / Deep Y R R)

**Score 71.0:** damage 17.0, sustain 50.5, utility 4.0, penalties −0.5. It's the base hammer loadout with R00851 swapped for a Twinblades Dormant Power.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R02144** Deep Grand Burning Scene | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades**; Attack power up when facing scarlet rot-afflicted enemy *(conditional)* |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%), plus Strength +2 and a small scarlet-rot bonus ≈ +42%. The hammer build gets +49%.
- **Sustain:** rally +2, max HP, regen, Hex → Trance, Flask Also Heals Allies. It lacks the hammer build's second max HP copy (R00851).
- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild).
- **Dormant Powers: Twinblades (R02144),** the only one.
- **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties (70.5):** **R00541** Deep Polished Burning Scene (FP Restoration upon Spear Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Twinblades**) or **R02109** Deep Grand Burning Scene (**Dormant Power Helps Discover Twinblades**; Improved Throwing Knife Damage *(0)*; Lightning Attack Power Up +2 *(off-focus, 0)*) in place of R02144. You only lose the scarlet-rot bonus.
- **Near-tie (70.2):** swap R01101 for **R00871** Grand Tranquil Scene (Changes compatible armament's skill to Flaming Strike at start of expedition *(0)*; Vigor +3; Character Skill Cooldown Reduction +3). Night Invader out, Vigor and Trance cooldown in: damage 5.8, sustain 54.8.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** start on the hammer until a twinblade drops, then the base Trance → chain → rally rhythm. Twinblade light strings are long and sweep wide, so Successive Attacks ramps quickly and the strings hit groups well.

**Trade-offs:** no `Physical Attack Up` and no chain-finisher tag. No twinblade-specific relic makes the cut. `Improved Twinblade Attack Power` is on R00601 (deep Blue) and R01973 (deep Green), and the Sealed Urn has neither deep color. The standard Blue copy, R00966 (with Endurance +3 and Strength +2), loses the single Blue normal slot to R00823. `HP Restoration upon Twinblade Attacks` doesn't beat rally or Hex → Trance either.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel

**Score 69.7 (2 curses):** damage 17.3, sustain 49.9, utility 4.0, penalties −1.5. The Urn's top total is higher (71.9, below), but this is the one to run. **Why it changed** (was R02059 at 69.0, 3 curses): rally +1 and +2 now stack, so R02012's +1 beside R01949's +2 beats R02059's Hex → Trance and physical negation.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Deep B | **R00222** Deep Polished Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades** |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted on Undertaker)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |

- **Curses: 2.** `Repeated Evasions Lower Damage Negation` (mild). `Reduced Rune Acquisition` is mild (−1, one copy).
- **Dormant Powers: Twinblades (R00222).** **`unverified_effect` flags:** none. **Rally:** R02012 (+1) and R01949 (+2), which stack.
- No Hex → Trance on this loadout: time Trance on its own cooldown.
- **Tied (69.7):** **R02123** Deep Grand Drizzly Scene ([Raider] Improved Arcane, Reduced Vigor *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades**; Critical Hits Earn Runes *(0)*) in place of R00222. Same score.
- **Also 69.7 (3 curses):** swap R02012 for **R00462** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)*). More sustain (54.4), but `All Resistances Down` and a flask curse.
- **Urn top total (71.9, 4 curses):** swap R02012 for **R01257** Deep Grand Tranquil Scene (Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*). Its `Increased Maximum HP` stacks with R00823's, which lifts sustain to 53.0, but it drops the rally pair, and `Lower Attack When Below Max HP` switches off damage every time you're chipped, which is all the time in a tank-and-rally loop. Not worth 2.2 points.
- **The Chalice (70.2) isn't a fit either:** R01931, **R00772** Grand Luminous Scene (Improved Stonedigger Sorcery *(0)*; Attack power increased for each Night Invader defeated; Faith +1), R00823 / R00222, R01257 (as above), **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*). **5 curses**, including `Lower Attack When Below Max HP`. Capped at 3 curses it drops to 68.9: R01931, **R01444** Grand Luminous Scene ([Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3), R00823 / R00222, R01949, **R01151** Deep Grand Luminous Scene ([Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies), with 1 curse (`Repeated Evasions Lower Damage Negation`) and sustain 48.4.

## Unknowns

- How Trance and Undertaker's moveset work with twinblades **(unverified)**.
- Whether the Dex swap is worth it on a Str/Dex twinblade (+12% guessed).
- How much a single Dormant Power raises twinblade drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, whether max HP copies really stack, Night Invader's real size.
