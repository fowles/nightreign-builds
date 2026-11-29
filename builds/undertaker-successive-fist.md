# Undertaker: Successive Attacks / Survivability, Paired Fists

> Paired-fist variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon fist`; re-run 2026-11-28 on the new relic DB, then again 2026-11-28 with defensive stacking (negation, poise and max HP copies now multiply), the data tool's effect sizes and the game's own vessel colors. The game gives the Sealed Urn a **G G B** normal row, so the recommended loadout is the one formerly listed under Fextralife's colors (R01101 in place of R01299), 71.0 (was 72.0). The search's Sealed Urn top is now a 3-curse loadout at 71.8 (below), not the pick. The Chalice, Urn and Spirit Shelter loadouts are unchanged. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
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
| Undertaker's Chalice | 73.5 | 37.8 | 32.2 | 11.5 | −8.1 | 4 |
| Sealed Undertaker's Urn, top total | 71.8 | 26.6 | 49.1 | 4.5 | −8.5 | 3 |
| Sealed Undertaker's Urn, recommended | **71.0** | 16.4 | 50.5 | 4.5 | −0.5 | 1 |
| Undertaker's Urn | 69.8 | 17.3 | 50.1 | 4.0 | −1.5 | 2 |
| Spirit Shelter Grail | 60.3 | 17.3 | 36.1 | 10.0 | −3.0 | 2 |

The Chalice leads by 2.5 points, but the Sealed Urn is still the pick for survivability: 18 more sustain and three fewer curses. For comparison, the single-hammer build scores 80.4 on the Sealed Urn. Fists cost 9.4 points, mostly from giving a deep Red slot to the Dormant Power: that slot holds R00851's stacking `Increased Maximum HP` on the hammer build.

## Best: Sealed Undertaker's Urn (Normal G G B / Deep Y R R)

**Score 71.0:** damage 16.4, sustain 50.5, utility 4.5, penalties −0.5. It's the base hammer loadout with R00851 swapped for a Fists Dormant Power. It has only 1 curse.

**Why this and not the 71.8 top:** the top swaps R01151 and R00162 for R00128 and R00851 (below). That's 0.8 more points, all damage, for 1.4 less sustain, 2 more curses, and no Hex → Trance or team flask. On a survivability build that's the wrong way to spend the slots.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00370** Deep Polished Burning Scene | **Dormant Power Helps Discover Fists**; Reduced FP Consumption |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%), plus Strength +2 ≈ +41%. The hammer build gets +49%, the difference being R00851's `Physical Attack Up +2`.
- **Sustain:** rally +2, max HP +10% and Great Church max HP, continuous regen, low-HP team regen, Hex → Trance, and Flask Also Heals Allies. It lacks the hammer build's second max HP copy (R00851).
- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild: Trance dashes, she mostly tanks).
- **Dormant Powers: Fists (R00370),** the only one.
- **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties (70.5):** another Fists Dormant Power in place of R00370, with filler that scores 0: **R01350** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Improved Perfuming Arts +1 *(0)*; **Dormant Power Helps Discover Fists**) or **R02142** Deep Grand Burning Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; **Dormant Power Helps Discover Fists**; Lightning Attack Power Up +2 *(off-focus, 0)*).
- **Top total (71.8, 3 curses):** R01101, R01931, R00823 / **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*), R00370, **R00851** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2). Damage 26.6, sustain 49.1, penalties −8.5. `Reduced Vigor and Arcane` costs ~5% max HP, `Reduced Intelligence and Dexterity` costs a little on fists, and `Near Death Reduces Max HP` bites when you rally back from low HP.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** start on the hammer until fists drop, then the same Trance → chain → rally rhythm as the base build. Paired fist strings are long, so Successive Attacks stays ramped nearly all the time. Fists reach less far than hammers, so lean on Hex to close the gap. R01151 then hands you Trance at once.

**Trade-offs:** no `Physical Attack Up` and no chain-finisher tag, so damage is the lowest of the fist options. None of the fist relics you own make the cut (`Improved Fist Attack Power`, `3+ Fists`, `HP Restoration upon Fist Attacks`).

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y), damage-leaning

**Score 73.5:** damage 37.8, sustain 32.2, utility 11.5, penalties −8.1. Unchanged by the re-run. It's the top fist total, with the chain-finisher tag, Night Invader, two `Physical Attack Up +4` copies and Character Skill cooldown, but 4 curses and 18 less sustain than the Sealed Urn.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Flail Attacks *(0)*; **Dormant Power Helps Discover Fists** |
| Deep G | **R02003** Deep Grand Tranquil Scene | Critical hits fill more of the Art gauge +1 *(curse: Reduced Rune Acquisition)*; Spark Aromatic in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 4.** `Reduced Vigor and Arcane` costs ~5% max HP (scored). `Reduced Damage Negation for Flask Usages`: drink between enemy strings. `Reduced Rune Acquisition` is mild. `Reduced Intelligence and Dexterity` is near-free, though Dex matters slightly on fists.
- **Dormant Powers: Fists (R01158).** It also carries Hex → Trance, so the slot does double duty.
- **`unverified_effect` flags:** none. **Rally:** R00128 (+2).
- **Fewer curses (73.0):** swap R02003 for **R02108** Deep Grand Tranquil Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP). Damage 29.8, sustain 38.1, 2 curses. It's 0.5 points behind and the better Chalice for this build's goal.

**Starter vessel (Undertaker's Urn, 69.8):** R00823, R01931, R01101 / **R01158**, **R01949** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)*), **R01060** Deep Grand Tranquil Scene ([Executor] Slowly Restore HP upon Ability Activation *(wasted)*; Sleep in Vicinity Improves Attack Power *(conditional)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)*). That's the base build's Urn alternative with R01158 (Fists Dormant Power) in deep Blue. 2 curses: `Repeated Evasions Lower Damage Negation` and `Reduced Intelligence and Dexterity` (Dex matters slightly on fists). Rally +2. One curse instead (69.6): swap R01060 for **R01089** Deep Grand Tranquil Scene (Improved Flask HP Restoration; Poise +3; Holy Damage Negation Up).

## Unknowns

- How Trance and Undertaker's moveset work with fists. No guide covers fists on her **(unverified)**.
- How much a single Dormant Power raises fist drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, whether max HP copies really stack, Night Invader's real size.
