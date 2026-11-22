# Undertaker: Successive Attacks / Survivability, Curved Sword

> Curved-sword variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon curved`. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), a **Curved Swords Dormant Power**, and the **`[Undertaker]` Dex swap**. The Dormant Power is there because curved swords aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. The Dex swap is there because a curved sword at her base Dex 13 isn't worth wielding.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: curved sword / starting hammer | 0.5 / 0.2 | Guess. Hammer until a curved sword drops |
> | `[Undertaker] Improved Dexterity, Reduced Vigor and Faith` | +20% on curved-sword hits | Dex 13 → 32 on a Dex-leaning curved sword (Scimitar, Shamshir). Twinblade uses +12%. **Guessed (unverified)** |
> | Dex-swap stat cost | −3.2 points | Vigor −5 (~4% max HP) and Faith −13 (~4% damage on a Faith A kit). Guess |
> | Curved Swords Dormant Power | 0 (required) | Owned: R00722 (standard Green), R01656 (deep Yellow), R00474 (deep Yellow, `Taking Damage Causes Death Buildup`: disqualified) |
> | Hammers Dormant Power | −1 | Would dilute the curved-sword drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Undertaker's Chalice | 67.8 | 43.2 | 27.3 | 10.5 | −13.2 | 3 |
| Sealed Undertaker's Urn (Fextralife colors G G B) | 64.1 | 27.5 | 39.3 | 4.5 | −7.2 | 2 |
| Sealed Undertaker's Urn (wiki.gg colors G B B) | **64.0** | 11.9 | 51.8 | 4.5 | −4.2 | 1 |
| Undertaker's Urn | 61.6 | 43.0 | 37.2 | 4.0 | −22.7 | 6 |
| Spirit Shelter Grail | 53.4 | 37.1 | 35.8 | 4.0 | −23.5 | — |

For comparison, the single-hammer build scores **76.0** on the Sealed Urn. Curved swords cost 12 points under these rules. Most of that comes from the two required relics: in the Sealed Urn, the Dormant Power takes the deep Yellow slot (losing Hex → Trance and Flask Also Heals Allies), and the only Dex swap that still fits is R01031 on the standard side, which pushes out Night Invader.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 64.0:** damage 11.9, sustain 51.8, utility 4.5, penalties −4.2. It has the highest sustain and fewest curses of any curved loadout.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag: unverified effect)*; Ultimate Art Auto Charge +3 |
| Normal B | **R01031** Grand Drizzly Scene | [Undertaker] Improved Dexterity, Reduced Vigor and Faith; Vigor +3; Dexterity +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01656** Deep Grand Luminous Scene | Twiggy Cracked Tear in possession at start of expedition *(0)*; **Dormant Power Helps Discover Curved Swords**; Reduced FP Consumption |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00215** Deep Polished Burning Scene | [Undertaker] Executing Art readies Character Skill; Magic Damage Negation Up |

- **Damage:** Dex swap (+20% on curved hits) × Art buff (~+7%) × Successive Attacks (~+6%) ≈ +30%. The hammer build gets +53%. No Night Invader and no `Physical Attack Up`.
- **Sustain:** rally +2, max HP +10% with Vigor +3 and Great Church max HP (Vigor −5 from the swap is scored as a penalty), continuous regen, low-HP team regen, Hex → Trance, and magic negation.
- **Curses: 1,** `Repeated Evasions Lower Damage Negation`: mild, since Trance dashes and she mostly tanks.
- **Dormant Powers: Curved Swords (R01656).** It's the only one, so drops aren't diluted.
- **Flags:** R01931's `Successive Attacks Boost Attack Power`, almost certainly a scanner miss on a fixed Remembrance effect. **Rally:** R00162 (+2).
- **Near-ties:**
  - 63.4: swap R00215 for **R00379** Deep Polished Burning Scene (Max stamina increased for each great enemy defeated at a Great Encampment *(0)*; Flask Also Heals Allies). You trade Hex → Trance and magic negation for a team flask.
  - 62.9: swap R00215 for **R00224** Deep Polished Burning Scene (Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Poison Resistance *(0)*). More damage (17.9), 2 curses, sustain 47.2.
- **Slot colors are disputed** for the normal row (wiki.gg G B B, Fextralife G G B). Under Fextralife's colors, the search picks **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(0)*; Attack power increased for each Night Invader defeated; Strength +2) in the second Green slot and moves R01031 to Blue. That drops R00823, and **R00851** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2) replaces R00215. It scores 64.1, but sustain falls to 39.3 and it has 2 curses. Check the Relic Rites screen.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** play the base hammer loop until a curved sword drops (the Dormant Power raises the odds), then switch. Curved-sword light strings are fast and long, so Successive Attacks ramps quickly inside Trance and rally refills between hits. Paired curved swords break stance well. Hex closes gaps and, through R00215, puts you straight back into Trance.

**Trade-offs:** about half the damage gain of the hammer build (+30% vs +53%) for similar sustain. Everything rests on the curved sword: until it drops you're a hammer Undertaker with no `Physical Attack Up` and no Night Invader. The +20% Dex-swap value is a guess. At +12% (the twinblade guess) this loadout scores 62.2.

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y), damage-leaning

**Score 67.8:** damage 43.2, sustain 27.3, utility 10.5, penalties −13.2. It's the highest curved total, but sustain is about half the Sealed Urn's, so it doesn't fit the survivability goal.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R00669** Deep Polished Drizzly Scene | [Undertaker] Improved Dexterity, Reduced Vigor and Faith; Physical Attack Up +3 *(curse: Reduced Faith and Strength)* |
| Deep G | **R00531** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)* |
| Deep Y | **R01656** Deep Grand Luminous Scene | Twiggy Cracked Tear in possession at start of expedition *(0)*; **Dormant Power Helps Discover Curved Swords**; Reduced FP Consumption |

- **Damage:** chain-finisher tag, Night Invader, Dex swap and two `Physical Attack Up` copies (+3, +4) on top of the Art buff and Successive Attacks ≈ +108%.
- **Curses: 3.** Two lower Strength (`Reduced Faith and Strength`, `Reduced Strength and Intelligence`), which hurts the starting hammer and Str/Dex curved swords. `Reduced Dexterity and Faith` partly undoes the Dex swap. Counting the swap, Faith is cut four times.
- **Dormant Powers: Curved Swords (R01656).** **Flags:** R01931. **Rally:** R00531 (+1 only).
- No max HP, no regen, no Hex → Trance. Chalice normal colors are disputed: Fextralife says R Y Y, which has no slot for the Necklace.

## Not recommended

- **Undertaker's Urn (starter vessel):** the best is 61.6 with **6 curses**. Capped at 3 curses it's 56.9. Its only Curved Swords Dormant Power that fits is R00722 in a normal Green slot, which costs Night Invader or max HP. Use the base hammer build on the Urn instead.
- **Curved-sword relics you own don't make any loadout.** `Improved Curved Sword Attack Power` is only on Red standard relics (R01050, R01798), and the only Necklace vessel with a Red-capable normal slot is the Chalice (White). `3+ Curved Swords` is worth ~2% on curved hits after availability. You own no `HP Restoration upon Curved Sword Attacks`.

## Unknowns

- How much the Dex swap gains on curved swords (+20% guessed).
- How Trance and Undertaker's moveset work with curved swords. No guide covers them on her **(unverified)**.
- How much a single Dormant Power raises curved-sword drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, vessel slot colors.
