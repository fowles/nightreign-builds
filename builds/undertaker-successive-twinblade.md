# Undertaker: Successive Attacks / Survivability, Twinblade

> Twinblade variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon twinblade`. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), and a **Twinblades Dormant Power**. The Dormant Power is there because twinblades aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. The `[Undertaker]` Dex swap is allowed but not required. At +12% on twinblade hits (guess) against its −3.2 stat cost, no loadout takes it.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: twinblade / starting hammer | 0.5 / 0.2 | Guess. Hammer until a twinblade drops |
> | Dex swap | +12% on twinblade hits, −3.2 stat cost | Guessed (Str/Dex twinblades) |
> | Twinblades Dormant Power | 0 (required) | Owned: R00222 (deep Blue), R00541 (deep Red), R01464 (deep Green), R00602 (deep Green, `Taking Damage Causes Death Buildup`: disqualified) |
> | Hammers Dormant Power | −1 | Would dilute the twinblade drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Sealed Undertaker's Urn (wiki.gg colors G B B) | **71.0** | 14.4 | 53.5 | 4.0 | −1.0 | 1 |
| Sealed Undertaker's Urn (Fextralife colors G G B) | 70.0 | 16.4 | 50.5 | 4.0 | −1.0 | 1 |
| Undertaker's Chalice | 69.0 | 35.3 | 39.6 | 10.0 | −16.0 | 5 |
| Undertaker's Urn | 64.4 | 16.4 | 49.9 | 4.0 | −6.0 | 2 |
| Spirit Shelter Grail | 59.4 | 23.0 | 43.9 | 10.0 | −17.5 | — |

For comparison, the single-hammer build scores 76.0 on the Sealed Urn. Twinblades cost 5 points, mostly from the Dormant Power taking a deep slot.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 71.0:** damage 14.4, sustain 53.5, utility 4.0, penalties −1.0. It's the base hammer loadout with R00224 (`Physical Attack Up +4`) swapped for a Twinblades Dormant Power.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag: unverified effect)*; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00541** Deep Polished Burning Scene | FP Restoration upon Spear Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Twinblades** |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%) ≈ +36%. The hammer build gets +53%.
- **Sustain:** the same as the hammer build: rally +2, max HP, regen, Hex → Trance, Flask Also Heals Allies.
- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild).
- **Dormant Powers: Twinblades (R00541),** the only one.
- **Flags:** R01931. **Rally:** R00162 (+2).
- **Slot colors are disputed.** Under Fextralife's G G B, **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(0)*; Attack power increased for each Night Invader defeated; Strength +2) replaces R01299. That scores 70.0.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** start on the hammer until a twinblade drops, then the base Trance → chain → rally rhythm. Twinblade light strings are long and sweep wide, so Successive Attacks ramps quickly and the strings hit groups well.

**Trade-offs:** no `Physical Attack Up` and no chain-finisher tag. No twinblade-specific relic makes the cut. Your only `Improved Twinblade Attack Power` (R00601) is a deep Blue relic, and the Sealed Urn has no deep Blue slot.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel

**Score 64.4:** damage 16.4, sustain 49.9, utility 4.0, penalties −6.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Deep B | **R00222** Deep Polished Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades** |
| Deep G | **R00462** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)* |
| Deep G | **R01836** Deep Grand Tranquil Scene | [Undertaker] Executing Art readies Character Skill; Cerulean Hidden Tear in possession at start of expedition *(0)*; Improved Affinity Damage Negation |

- **Curses: 2.** `Reduced Damage Negation for Flask Usages` (mild) and `All Resistances Down` (−3).
- **Dormant Powers: Twinblades (R00222).** **Flags:** R01931. **Rally:** R00462 (+1).
- The Chalice (69.0) scores higher, but it has **5 curses**, including `Lower Attack When Below Max HP`, and only 39.6 sustain. It doesn't fit the survivability goal.

## Unknowns

- How Trance and Undertaker's moveset work with twinblades **(unverified)**.
- Whether the Dex swap is worth it on a Str/Dex twinblade (+12% guessed).
- How much a single Dormant Power raises twinblade drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, vessel slot colors.
