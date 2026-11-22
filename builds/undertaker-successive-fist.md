# Undertaker: Successive Attacks / Survivability, Paired Fists

> Paired-fist variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon fist`. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), and a **Fists Dormant Power**. The Dormant Power is there because fists aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. No stat swap: fists scale on Str/Dex, and her Str A covers it.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: fists / starting hammer | 0.5 / 0.2 | Guess. Hammer until fists drop |
> | `3+ Fists` availability | 0.25 | Fists often come paired |
> | `Wielding Two Armaments` stance-breaking | 3 points | Hand-weighted |
> | Dexterity relic tiers | 0.5 / 0.8 / 1 | Slight Dex scaling on fists |
> | Fists Dormant Power | 0 (required) | Owned: R00253, R00370, R00390, R01350 (deep Red); R00594 (deep Green); R01158, R01290 (deep Blue); R01119 (standard Blue) |
> | Hammers Dormant Power | −1 | Would dilute the fist drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Undertaker's Chalice | 71.9 | 19.2 | 48.4 | 10.0 | −5.7 | 2 |
| Sealed Undertaker's Urn (wiki.gg colors G B B) | **71.8** | 15.3 | 53.5 | 4.0 | −1.0 | 1 |
| Sealed Undertaker's Urn (Fextralife colors G G B) | 70.8 | 17.3 | 50.5 | 4.0 | −1.0 | 1 |
| Undertaker's Urn | 67.1 | 16.4 | 52.6 | 4.0 | −6.0 | 2 |
| Spirit Shelter Grail | 55.8 | 16.4 | 37.9 | 10.0 | −8.5 | — |

The Chalice and the Sealed Urn are tied. The Sealed Urn is the pick for survivability: 5 more sustain and one fewer curse. For comparison, the single-hammer build scores 76.0 on the Sealed Urn. Fists cost 4 points, mostly from giving a deep slot to the Dormant Power.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 71.8:** damage 15.3, sustain 53.5, utility 4.0, penalties −1.0. It's the base hammer loadout with R00224 (`Physical Attack Up +4`) swapped for a Fists Dormant Power. Sustain is unchanged, and it has only 1 curse.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag: unverified effect)*; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00253** Deep Polished Burning Scene | **Dormant Power Helps Discover Fists**; Physical attack power increases after using grease items |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%), plus a small grease bonus ≈ +38%. The hammer build gets +53%, the difference being `Physical Attack Up +4`.
- **Sustain:** the same as the hammer build: rally +2, max HP +10% / Vigor +2 / Great Church max HP, continuous regen, low-HP team regen, Hex → Trance, and Flask Also Heals Allies.
- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild: Trance dashes, she mostly tanks).
- **Dormant Powers: Fists (R00253),** the only one.
- **Flags:** R01931. **Rally:** R00162 (+2).
- **Near-tie (71.5):** **R00370** Deep Polished Burning Scene (Dormant Power Helps Discover Fists; Reduced FP Consumption) instead of R00253. FP economy instead of the grease bonus.
- **Slot colors are disputed** (wiki.gg G B B, Fextralife G G B). Under Fextralife's colors, **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(0)*; Attack power increased for each Night Invader defeated; Strength +2) replaces R01299. That scores 70.8, and you lose Vigor +2 for Strength +2.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** start on the hammer until fists drop, then the same Trance → chain → rally rhythm as the base build. Paired fist strings are long, so Successive Attacks stays ramped nearly all the time. Fists reach less far than hammers, so lean on Hex to close the gap. R01151 then hands you Trance at once.

**Trade-offs:** no `Physical Attack Up` and no chain-finisher tag, so damage is the lowest of the fist options. None of the fist relics you own make the cut (`Improved Fist Attack Power`, `3+ Fists`, `HP Restoration upon Fist Attacks`).

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y)

**Score 71.9:** damage 19.2, sustain 48.4, utility 10.0, penalties −5.7. This one carries the chain-finisher tag and Character Skill cooldown, with 2 curses.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Flail Attacks *(0)*; **Dormant Power Helps Discover Fists** |
| Deep G | **R00186** Deep Polished Tranquil Scene | Flask Also Heals Allies; Attack power up when facing poison-afflicted enemy |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 2.** `Reduced Vigor and Arcane` costs ~5% max HP (scored). `Reduced Intelligence and Dexterity` is near-free, though Dex matters slightly on fists.
- **Dormant Powers: Fists (R01158).** It also carries Hex → Trance, so the slot does double duty.
- **Flags:** R01931. **Rally:** R00128 (+2).
- Chalice normal colors are disputed: Fextralife says R Y Y, which has no slot for the Necklace.

**Starter vessel (Undertaker's Urn, 67.1):** R00823, R01931, R01101 / **R01158**, R00462, R00246. That's the base build's Urn alternative with R01158 (Fists Dormant Power) in deep Blue and R00246 (Improved Damage Negation at Low HP; Improved Affinity Damage Negation) in place of R01421. 2 curses: `Reduced Damage Negation for Flask Usages` and `All Resistances Down`. Rally +1.

## Unknowns

- How Trance and Undertaker's moveset work with fists. No guide covers fists on her **(unverified)**.
- How much a single Dormant Power raises fist drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, vessel slot colors.
