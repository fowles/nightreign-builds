# Undertaker: Successive Attacks / Survivability, Paired Fists

> Paired-fist variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon fist`; re-run 2026-11-28 on the new relic DB, then again 2026-11-28 with defensive stacking (negation, poise and max HP copies now multiply), the data tool's effect sizes and the game's own vessel colors. The game gives the Sealed Urn a **G G B** normal row, so the recommended loadout is the one formerly listed under Fextralife's colors (R01101 in place of R01299), 71.0 (was 72.0). The search's Sealed Urn top is now a 3-curse loadout at 71.8 (below), not the pick. The Chalice, Urn and Spirit Shelter loadouts are unchanged. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table. Re-scored 2026-11-29 after the shared curse table (melee/ranged split) and the stacking rally +1/+2 pair: the pick moves from the Sealed Urn (71.0) to the Chalice (75.7), whose rally pair and R00823 in White beat it on total and sustain; the starter Urn rises to 73.6 the same way.
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), and a **Fists Dormant Power**. The Dormant Power is there because fists aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. No stat swap: fists scale on Str/Dex, and her Str A covers it.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: fists / starting hammer | 0.5 / 0.2 | Guess. Hammer until fists drop |
> | `3+ Fists` availability | 0.25 | Fists often come paired |
> | `Wielding Two Armaments` stance-breaking | 3 points | Hand-weighted |
> | Dexterity relic tiers | 0.5 / 0.8 / 1 | Slight Dex scaling on fists |
> | Fists Dormant Power | 0 (required) | Owned: R00370, R00390, R01350, R02142 (deep Red); R00594 (deep Green); R01158, R01290 (deep Blue); R01119 (standard Blue) |
> | Hammers Dormant Power | −1 | Would dilute the fist drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Undertaker's Chalice | **75.7** | 18.7 | 53.7 | 10.0 | −6.7 | 3 |
| Undertaker's Urn | 73.6 | 17.3 | 58.3 | 4.0 | −6.0 | 3 |
| Sealed Undertaker's Urn, top total | 71.8 | 26.6 | 49.1 | 4.5 | −8.5 | 3 |
| Sealed Undertaker's Urn, fewest curses | 71.0 | 16.4 | 50.5 | 4.5 | −0.5 | 1 |
| Spirit Shelter Grail | 62.1 | 17.3 | 38.8 | 10.0 | −4.0 | 3 |

The Chalice now leads by 4.7 points over the old Sealed Urn pick and has more sustain (53.7 vs 50.5), so it's the pick, at the price of two more (mild) curses. For comparison, the single-hammer build scores 80.4 on the Sealed Urn. Fists cost 4.7 points, mostly from the deep slot the Dormant Power takes.

## Best: Undertaker's Chalice (Normal G Y W / Deep B G Y)

**Score 75.7:** damage 18.7, sustain 53.7, utility 10.0, penalties −6.7.

**Why it changed** (was the Sealed Urn at 71.0; the old Chalice pick scored 73.5): rally +1 and +2 now stack, so R02012's +1 beside R00128's +2 is worth far more than before, and the White slot takes R00823 (max HP and regen) instead of R01299's Night Invader. None of the curse-table changes touch this loadout's curses.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Flail Attacks *(0)*; **Dormant Power Helps Discover Fists** |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted on Undertaker)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Damage:** chain-finisher tag (~+9.6%) × Art buff (~+7%) × Successive Attacks (~+6%) × `Physical Attack Up +4` (+12%), plus Two-Armaments stance-breaking ≈ +47%. No Night Invader.
- **Sustain:** rally +1 and +2 together (≈2.53 bars per fight), max HP, continuous regen and low-HP team regen, Improved Flask HP Restoration, and Hex → Trance. `Reduced Vigor and Arcane` costs ~5% max HP (scored in penalties).
- **Utility:** Character Skill Cooldown Reduction +3 (Trance uptime) and Auto Charge +3 (hand-weighted).
- **Curses: 3, all mild.** `Reduced Vigor and Arcane` (Arcane is free; the Vigor is scored). `Reduced Rune Acquisition` (−1, one copy). `Reduced Intelligence and Dexterity` is near-free, though Dex matters slightly on fists.
- **Dormant Powers: Fists (R01158),** the only one. It also carries Hex → Trance, so the slot does double duty.
- **`unverified_effect` flags:** none. **Rally:** R02012 (+1) and R00128 (+2), which stack.
- **Near-ties:**
  - 75.6: swap R02012 for **R00462** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)*). More sustain (58.3), but 4 curses, `All Resistances Down` among them.
  - 75.0, damage-leaning: R01931, R01444, **R01299** Grand Drizzly Scene ([Raider] Duration of Ultimate Art extended *(wasted)*; Attack power increased for each Night Invader defeated; Vigor +2) / R01158, **R01065** Deep Grand Tranquil Scene (Defeating enemies fills more of the Art gauge +1 *(curse: Repeated Evasions Lower Damage Negation)*; Greenspill Crystal Tear in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Ultimate Art Charging Impaired)*), R00128. Damage 37.8, sustain 32.2, 4 curses. `Ultimate Art Charging Impaired` is now −3 (was −10), which is what lets it climb this high; 21 less sustain is why it isn't the pick.
  - **2 curses (73.0):** R01931, R01444, R01299 / R01158, **R02108** Deep Grand Tranquil Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP), R00128. Damage 29.8, sustain 38.1.
- **Unlock:** Undertaker's remembrance (wiki.gg says quest 2; other guides say Chapter 5) **(unverified)**.

**Loop:** start on the hammer until fists drop, then the same Trance → chain → rally rhythm as the base build. Paired fist strings are long, so Successive Attacks stays ramped nearly all the time and the chain-finisher tag procs often. Fists reach less far than hammers, so lean on Hex to close the gap. R01158 then hands you Trance at once.

**Trade-offs:** no Night Invader and no Flask Also Heals Allies. None of the fist relics you own make the cut (`Improved Fist Attack Power`, `3+ Fists`, `HP Restoration upon Fist Attacks`).

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel

**Score 73.6:** damage 17.3, sustain 58.3, utility 4.0, penalties −6.0. It's the base build's Urn loadout with R01158 (Fists Dormant Power, which also keeps Hex → Trance) in deep Blue. Was 69.8 with R01060; the rally pair moved it.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Flail Attacks *(0)*; **Dormant Power Helps Discover Fists** |
| Deep G | **R00462** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)* |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |

- **Curses: 3.** `All Resistances Down` (−3, one copy), `Reduced Damage Negation for Flask Usages` (drink between enemy strings), `Repeated Evasions Lower Damage Negation` (mild).
- **Dormant Powers: Fists (R01158).** **`unverified_effect` flags:** none. **Rally:** R00462 (+1) and R01949 (+2).
- **2 curses (73.4):** swap R00462 for **R02012** (as above). Sustain 53.7; trades `All Resistances Down` and the flask curse for `Reduced Rune Acquisition`.

## Fewest curses: Sealed Undertaker's Urn (Normal G G B / Deep Y R R)

**Score 71.0 (1 curse):** damage 16.4, sustain 50.5, utility 4.5, penalties −0.5. The previous pick: the base hammer loadout with R00851 swapped for a Fists Dormant Power. Take it if you want a single curse; it's 4.7 behind the Chalice.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00370** Deep Polished Burning Scene | **Dormant Power Helps Discover Fists**; Reduced FP Consumption |

- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild: Trance dashes, she mostly tanks). **Dormant Powers: Fists (R00370),** the only one. **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties (70.5):** **R01350** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Improved Perfuming Arts +1 *(0)*; **Dormant Power Helps Discover Fists**) or **R02142** Deep Grand Burning Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; **Dormant Power Helps Discover Fists**; Lightning Attack Power Up +2 *(off-focus, 0)*) in place of R00370.
- **Sealed Urn top total (71.8, 3 curses):** swap R01151 and R00162 for **R00128** (as above) and **R00851** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2). Damage 26.6, sustain 49.1, penalties −8.5, and no Hex → Trance or team flask.
- **Unlock:** 4 Sovereign Sigils.

## Unknowns

- How Trance and Undertaker's moveset work with fists. No guide covers fists on her **(unverified)**.
- How much a single Dormant Power raises fist drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, whether max HP copies really stack, Night Invader's real size.
