# Undertaker: Successive Attacks / Survivability, Twinblade

> Twinblade variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon twinblade`; re-run 2026-11-28 on the new relic DB. The Sealed Urn's Dormant Power moves to the new R02144 (R00541 is now a near-tie), and the starter Urn swaps in the new R01949 (rally +2) and R02059. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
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
| Sealed Undertaker's Urn (wiki.gg colors G B B) | **72.0** | 15.0 | 53.5 | 4.0 | −0.5 | 1 |
| Sealed Undertaker's Urn (Fextralife colors G G B) | 71.0 | 17.0 | 50.5 | 4.0 | −0.5 | 1 |
| Undertaker's Chalice | 69.5 | 35.3 | 39.6 | 10.0 | −15.5 | 5 |
| Undertaker's Urn | 69.0 | 18.1 | 51.0 | 4.0 | −4.0 | 3 |
| Spirit Shelter Grail | 62.7 | 23.9 | 40.8 | 10.0 | −12.0 | 5 |

For comparison, the single-hammer build scores 76.5 on the Sealed Urn. Twinblades cost 4.5 points, mostly from the Dormant Power taking a deep slot.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 72.0:** damage 15.0, sustain 53.5, utility 4.0, penalties −0.5. It's the base hammer loadout with R00224 (`Physical Attack Up +4`) swapped for a Twinblades Dormant Power.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R02144** Deep Grand Burning Scene | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades**; Attack power up when facing scarlet rot-afflicted enemy *(conditional)* |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%), plus a small scarlet-rot bonus ≈ +38%. The hammer build gets +53%.
- **Sustain:** the same as the hammer build: rally +2, max HP, regen, Hex → Trance, Flask Also Heals Allies.
- **Curses: 1,** `Repeated Evasions Lower Damage Negation` (mild).
- **Dormant Powers: Twinblades (R02144),** the only one.
- **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties (71.5):** **R00541** Deep Polished Burning Scene (FP Restoration upon Spear Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Twinblades**) or **R02109** Deep Grand Burning Scene (**Dormant Power Helps Discover Twinblades**; Improved Throwing Knife Damage *(0)*; Lightning Attack Power Up +2 *(off-focus, 0)*) in place of R02144. You only lose the scarlet-rot bonus.
- **Slot colors are disputed.** Under Fextralife's G G B, **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(0)*; Attack power increased for each Night Invader defeated; Strength +2) replaces R01299. That scores 71.0.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** start on the hammer until a twinblade drops, then the base Trance → chain → rally rhythm. Twinblade light strings are long and sweep wide, so Successive Attacks ramps quickly and the strings hit groups well.

**Trade-offs:** no `Physical Attack Up` and no chain-finisher tag. No twinblade-specific relic makes the cut. `Improved Twinblade Attack Power` is on R00601 (deep Blue) and R01973 (deep Green), and the Sealed Urn has neither deep color. The standard Blue copy, R00966 (with Endurance +3 and Strength +2), loses its slot to R00823 or Night Invader. `HP Restoration upon Twinblade Attacks` doesn't beat rally or Hex → Trance either.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel

**Score 69.0:** damage 18.1, sustain 51.0, utility 4.0, penalties −4.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Deep B | **R00222** Deep Polished Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades** |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |
| Deep G | **R02059** Deep Grand Tranquil Scene | [Undertaker] Executing Art readies Character Skill; Attack power up when facing poison-afflicted enemy +1 *(conditional; curse: Reduced Strength and Intelligence)*; Improved Physical Damage Negation +2 *(curse: Reduced Rune Acquisition)* |

- **Curses: 3.** `Repeated Evasions Lower Damage Negation` (mild). `Reduced Strength and Intelligence` costs a little on her Str-scaling kit (scored). `Reduced Rune Acquisition` is mild.
- **Dormant Powers: Twinblades (R00222).** **`unverified_effect` flags:** none. **Rally:** R01949 (+2).
- **Tied (69.0):** **R02123** Deep Grand Drizzly Scene ([Raider] Improved Arcane, Reduced Vigor *(wasted on Undertaker)*; **Dormant Power Helps Discover Twinblades**; Critical Hits Earn Runes *(0)*) in place of R00222. Same score.
- The Chalice (69.5) scores a touch higher, but it has **5 curses**, including `Lower Attack When Below Max HP`, and only 39.6 sustain. It doesn't fit the survivability goal.

## Unknowns

- How Trance and Undertaker's moveset work with twinblades **(unverified)**.
- Whether the Dex swap is worth it on a Str/Dex twinblade (+12% guessed).
- How much a single Dormant Power raises twinblade drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, vessel slot colors.
