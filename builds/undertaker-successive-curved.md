# Undertaker: Successive Attacks / Survivability, Curved Sword

> Curved-sword variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon curved`; re-run 2026-11-28 on the new relic DB. R00215 is gone, so the Sealed Urn now takes R00379 (Flask Also Heals Allies) in its place, and the new Blue Curved Swords Dormant Power R02086 lifts the Chalice and Urn. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table.
>
> **Requirements for every loadout:** rally, Glass Necklace (R01931), a **Curved Swords Dormant Power**, and the **`[Undertaker]` Dex swap**. The Dormant Power is there because curved swords aren't in Undertaker's default drop pool; it's scored neutral, since every loadout carries one. The Dex swap is there because a curved sword at her base Dex 13 isn't worth wielding.
>
> | Model input (differs from base) | Value | Note |
> |---|---|---|
> | Coverage: curved sword / starting hammer | 0.5 / 0.2 | Guess. Hammer until a curved sword drops |
> | `[Undertaker] Improved Dexterity, Reduced Vigor and Faith` | +20% on curved-sword hits | Dex 13 → 32 on a Dex-leaning curved sword (Scimitar, Shamshir). Twinblade uses +12%. **Guessed (unverified)** |
> | Dex-swap stat cost | −3.2 points | Vigor −5 (~4% max HP) and Faith −13 (~4% damage on a Faith A kit). Guess |
> | Curved Swords Dormant Power | 0 (required) | Owned: R00722 (standard Green), R02086 (standard Blue), R01656 (deep Yellow), R02037 (deep Blue) |
> | Hammers Dormant Power | −1 | Would dilute the curved-sword drops |

## Results

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Undertaker's Chalice | 69.3 | 49.9 | 36.9 | 4.0 | −21.5 | 6 |
| Undertaker's Urn | 68.3 | 42.5 | 36.9 | 4.0 | −15.2 | 5 |
| Sealed Undertaker's Urn (Fextralife colors G G B) | 64.6 | 27.5 | 39.3 | 4.5 | −6.7 | 2 |
| Sealed Undertaker's Urn (wiki.gg colors G B B) | **63.9** | 11.9 | 51.2 | 4.5 | −3.7 | 1 |
| Spirit Shelter Grail | 56.1 | 30.1 | 38.1 | 4.0 | −16.1 | 5 |

The Chalice and Urn totals are higher, but they get there with 5–6 curses and about 15 points less sustain, so the Sealed Urn stays the pick for a survivability build. For comparison, the single-hammer build scores **76.5** on the Sealed Urn. Curved swords cost about 12.6 points under these rules. Most of that comes from the two required relics: in the Sealed Urn, the Dormant Power takes the deep Yellow slot (losing Hex → Trance), and the only Dex swap that still fits is R01031 on the standard side, which pushes out Night Invader.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 63.9:** damage 11.9, sustain 51.2, utility 4.5, penalties −3.7. It has the highest sustain and fewest curses of any curved loadout.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R01031** Grand Drizzly Scene | [Undertaker] Improved Dexterity, Reduced Vigor and Faith; Vigor +3; Dexterity +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01656** Deep Grand Luminous Scene | Twiggy Cracked Tear in possession at start of expedition *(0)*; **Dormant Power Helps Discover Curved Swords**; Reduced FP Consumption |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00379** Deep Polished Burning Scene | Max stamina increased for each great enemy defeated at a Great Encampment *(stamina, 0)*; Flask Also Heals Allies |

- **Damage:** Dex swap (+20% on curved hits) × Art buff (~+7%) × Successive Attacks (~+6%) ≈ +30%. The hammer build gets +53%. No Night Invader and no `Physical Attack Up`.
- **Sustain:** rally +2, max HP +10% with Vigor +3 and Great Church max HP (Vigor −5 from the swap is scored as a penalty), continuous regen, low-HP team regen, and Flask Also Heals Allies.
- **Curses: 1,** `Repeated Evasions Lower Damage Negation`: mild, since Trance dashes and she mostly tanks.
- **Dormant Powers: Curved Swords (R01656).** It's the only one, so drops aren't diluted.
- **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties:**
  - 63.9 (tied): swap R00379 for **R01264** Deep Grand Burning Scene (Improved Perfuming Arts +1 *(0)*; Flask Also Heals Allies; Improved Rot Resistance +1 *(0)*). Same score, same team flask.
  - 63.6: swap R00379 for **R01676** Deep Grand Burning Scene ([Undertaker] Executing Art readies Character Skill; Bloodboil Aromatic in possession at start of expedition *(0)*; Draw enemy attention while guarding). You trade the team flask for Hex → Trance.
  - 63.4: swap R00379 for **R00224** Deep Polished Burning Scene (Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Poison Resistance *(0)*). More damage (17.9), 2 curses, sustain 47.2.
- **Slot colors are disputed** for the normal row (wiki.gg G B B, Fextralife G G B). Under Fextralife's colors, the search picks **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(0)*; Attack power increased for each Night Invader defeated; Strength +2) in the second Green slot and moves R01031 to Blue. That drops R00823, and **R00851** Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2) replaces R00379. It scores 64.6, but sustain falls to 39.3 and it has 2 curses. Check the Relic Rites screen.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** play the base hammer loop until a curved sword drops (the Dormant Power raises the odds), then switch. Curved-sword light strings are fast and long, so Successive Attacks ramps quickly inside Trance and rally refills between hits. Paired curved swords break stance well. Hex closes gaps and starts the Art buff, but this loadout has no Hex → Trance (take R01676 if you want it back), so time Trance on its own 14 s cooldown. Drink when allies are hurt: R00379 heals them too.

**Trade-offs:** about half the damage gain of the hammer build (+30% vs +53%) for similar sustain. Everything rests on the curved sword: until it drops you're a hammer Undertaker with no `Physical Attack Up` and no Night Invader. The +20% Dex-swap value is a guess. At +12% (the twinblade guess) this loadout scores 62.1.

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y), damage-leaning

**Score 68.8:** damage 35.6, sustain 29.3, utility 10.5, penalties −6.7. Sustain is well under the Sealed Urn's, so it doesn't fit the survivability goal, but it has the chain-finisher tag and only 2 curses. The Chalice's top curved total, 69.3, needs 6 curses (below).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R00669** Deep Polished Drizzly Scene | [Undertaker] Improved Dexterity, Reduced Vigor and Faith; Physical Attack Up +3 *(curse: Reduced Faith and Strength)* |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |
| Deep Y | **R01656** Deep Grand Luminous Scene | Twiggy Cracked Tear in possession at start of expedition *(0)*; **Dormant Power Helps Discover Curved Swords**; Reduced FP Consumption |

- **Damage:** chain-finisher tag, Night Invader, Dex swap and `Physical Attack Up +3` on top of the Art buff and Successive Attacks ≈ +89%.
- **Curses: 2.** `Reduced Faith and Strength` hurts the starting hammer and Str/Dex curved swords, and with the swap Faith is cut twice. `Repeated Evasions Lower Damage Negation` is mild.
- **Dormant Powers: Curved Swords (R01656).** **`unverified_effect` flags:** none. **Rally:** R01949 (+2).
- No max HP, no regen, no Hex → Trance. Chalice normal colors are disputed: Fextralife says R Y Y, which has no slot for the Necklace.
- **Chalice top total (69.3, 6 curses):** R01931; **R00772** Grand Luminous Scene (Improved Stonedigger Sorcery *(0)*; Attack power increased for each Night Invader defeated; Faith +1); **R02086** Grand Drizzly Scene (**Dormant Power Helps Discover Curved Swords**; Attack power up when facing scarlet rot-afflicted enemy *(conditional)*; Physical Attack Up +2); R00669 (as above); **R01257** Deep Grand Tranquil Scene (Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*); **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*). Damage 49.9, sustain 36.9, penalties −21.5. `Lower Attack When Below Max HP` switches off damage every time you're chipped, which is all the time in a tank-and-rally loop, and Strength, Dex and Vigor are each cut. Not worth 0.5 points.

## Not recommended

- **Undertaker's Urn (starter vessel):** the best is 68.3 with **5 curses**: R02086 (Dormant Power, normal Blue), R01931, R01101, R00669, R01949 and R01257, including `Lower Attack When Below Max HP`. Capped at 3 curses it's 63.8, and that one carries `Taking Damage Causes Rot Buildup` (R02075). Use the base hammer build on the Urn instead.
- **Curved-sword relics you own don't make any loadout.** `Improved Curved Sword Attack Power` is only on Red standard relics (R01050, R01798), and the only Necklace vessel with a Red-capable normal slot is the Chalice (White). `3+ Curved Swords` is worth ~2% on curved hits after availability. `HP Restoration upon Curved Sword Attacks` (R00601, R01414 Blue; R02131 Green; all deep) loses its slot to rally, the Dex swap or the Dormant Power.

## Unknowns

- How much the Dex swap gains on curved swords (+20% guessed).
- How Trance and Undertaker's moveset work with curved swords. No guide covers them on her **(unverified)**.
- How much a single Dormant Power raises curved-sword drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, vessel slot colors.
