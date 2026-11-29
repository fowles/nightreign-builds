# Undertaker: Successive Attacks / Survivability, Curved Sword

> Curved-sword variant of [undertaker-successive.md](undertaker-successive.md). Run 2026-11-21 with `scripts/undertaker_successive.py --weapon curved`; re-run 2026-11-28 on the new relic DB, then again 2026-11-28 with defensive stacking (negation, poise and max HP copies now multiply), the data tool's effect sizes and the game's own vessel colors. The game gives the Sealed Urn a **G G B** normal row, so the old wiki.gg G B B pick (R01031 and R00823 both in Blue) no longer fits: the Sealed Urn's best is now the loadout that used to be listed under Fextralife's colors, 64.6 (was 63.9). The Chalice, Urn and Spirit Shelter loadouts are unchanged. The playstyle, the fight model and the Glass Necklace lock are the same as the base build. Read that file for the full model table. Re-scored 2026-11-29 after the shared curse table (melee/ranged split) and the stacking rally +1/+2 pair: every vessel's top loadout and total is unchanged; only the starter Urn's 3-curse cap moved (65.3 with R02012's rally +1, was 63.8 with R02075's `Taking Damage Causes Rot Buildup`).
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
| Sealed Undertaker's Urn | **64.6** | 27.5 | 39.3 | 4.5 | −6.7 | 2 |
| Spirit Shelter Grail | 56.1 | 30.1 | 38.1 | 4.0 | −16.1 | 5 |

The Chalice and Urn totals are higher, but they get there with 5–6 curses, including `Lower Attack When Below Max HP`, and a little less sustain, so the Sealed Urn stays the pick for a survivability build. For comparison, the single-hammer build scores **80.4** on the Sealed Urn. Curved swords cost about 15.8 points under these rules. Most of that comes from the two required relics: in the Sealed Urn, the Dormant Power takes the deep Yellow slot (losing Hex → Trance), and the only Dex swap that still fits is R01031 in the single Blue normal slot, which pushes out R00823 (max HP and regen).

## Best: Sealed Undertaker's Urn (Normal G G B / Deep Y R R)

**Score 64.6:** damage 27.5, sustain 39.3, utility 4.5, penalties −6.7. It has 2 curses against the 5–6 of the higher-scoring Chalice and Urn loadouts, and more sustain than either.

**Why it changed:** with one Blue normal slot, R01031 (the only standard Dex swap) and R00823 can't both go in. The search fills the second Green slot with R01101 (Night Invader) and, with max HP copies now stacking, takes R00851's `Increased Maximum HP` over R00379's team flask.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R01031** Grand Drizzly Scene | [Undertaker] Improved Dexterity, Reduced Vigor and Faith; Vigor +3; Dexterity +3 |
| Deep Y | **R01656** Deep Grand Luminous Scene | Twiggy Cracked Tear in possession at start of expedition *(0)*; **Dormant Power Helps Discover Curved Swords**; Reduced FP Consumption |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Undertaker)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Damage:** Night Invader (+20%) × Dex swap (+20% on curved hits) × Art buff (~+7%) × Successive Attacks (~+6%) × Physical Attack Up +2 (+6%) ≈ +69%. The hammer build gets +49%: the Dex swap more than makes up for the lost hammer share, on paper.
- **Sustain:** rally +2, max HP +10% with Vigor +3 and Great Church max HP (Vigor −5 from the swap is scored as a penalty). No regen, no team flask and no Hex → Trance.
- **Curses: 2.** `Repeated Evasions Lower Damage Negation` is mild, since Trance dashes and she mostly tanks. `Near Death Reduces Max HP` is a real cost when you rally back from low HP (scored −3).
- **Dormant Powers: Curved Swords (R01656).** It's the only one, so drops aren't diluted.
- **`unverified_effect` flags:** none. **Rally:** R00162 (+2).
- **Near-ties:**
  - 62.8: swap R01031 for **R02086** Grand Drizzly Scene (**Dormant Power Helps Discover Curved Swords**; Attack power up when facing scarlet rot-afflicted enemy *(conditional)*; Physical Attack Up +2) and R01656 for **R00520** Deep Polished Luminous Scene ([Undertaker] Improved Dexterity, Reduced Vigor and Faith; Improved Rot Resistance +1 *(0)*). The Dormant Power moves to the standard side and the Dex swap to the deep side.
  - **Most sustain (61.6):** R00722 Polished Tranquil Scene (**Dormant Power Helps Discover Curved Swords**; Improved Invisibility Sorcery *(0)*), R01931, **R00823** Dark Night of the Fathom (Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low) / **R00520** (as above), R00162, R00851. Sustain 51.4, damage 12.9, 2 curses (the same two). It's closest to the old pick: max HP, regen and team regen, but no Night Invader.
  - **1 curse (60.8):** swap R00851 for **R00379** Deep Polished Burning Scene (Max stamina increased for each great enemy defeated at a Great Encampment *(stamina, 0)*; Flask Also Heals Allies). Drops `Near Death Reduces Max HP`; sustain 36.1. **R01264** Deep Grand Burning Scene (Improved Perfuming Arts +1 *(0)*; Flask Also Heals Allies; Improved Rot Resistance +1 *(0)*) ties it.
- **Unlock:** 4 Sovereign Sigils.

**Loop:** play the base hammer loop until a curved sword drops (the Dormant Power raises the odds), then switch. Curved-sword light strings are fast and long, so Successive Attacks ramps quickly inside Trance and rally refills between hits. Paired curved swords break stance well. Hex closes gaps and starts the Art buff, but this loadout has no Hex → Trance, so time Trance on its own 14 s cooldown. With no regen on this loadout, rally is your only heal between flasks: keep chaining.

**Trade-offs:** about half the sustain of the hammer build (39.3 vs 59.2), for more damage once the curved sword drops. Everything rests on the curved sword: until it drops you're a hammer Undertaker with only `Physical Attack Up +2`. The +20% Dex-swap value is a guess. At +12% (the twinblade guess) this loadout scores 62.3.

## Alternative: Undertaker's Chalice (Normal G Y W / Deep B G Y), damage-leaning

**Score 68.8:** damage 35.6, sustain 29.3, utility 10.5, penalties −6.7. Unchanged by the re-run. Sustain is 10 under the Sealed Urn's, so it doesn't fit the survivability goal, but it has the chain-finisher tag and only 2 curses. The Chalice's top curved total, 69.3, needs 6 curses (below).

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
- No max HP, no regen, no Hex → Trance.
- **Chalice top total (69.3, 6 curses):** R01931; **R00772** Grand Luminous Scene (Improved Stonedigger Sorcery *(0)*; Attack power increased for each Night Invader defeated; Faith +1); **R02086** Grand Drizzly Scene (**Dormant Power Helps Discover Curved Swords**; Attack power up when facing scarlet rot-afflicted enemy *(conditional)*; Physical Attack Up +2); R00669 (as above); **R01257** Deep Grand Tranquil Scene (Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*); **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*). Damage 49.9, sustain 36.9, penalties −21.5. `Lower Attack When Below Max HP` switches off damage every time you're chipped, which is all the time in a tank-and-rally loop, and Strength, Dex and Vigor are each cut. Not worth 0.5 points.

## Not recommended

- **Undertaker's Urn (starter vessel):** the best is 68.3 with **5 curses**: R02086 (Dormant Power, normal Blue), R01931, R01101, R00669, R01949 and R01257, including `Lower Attack When Below Max HP`. Capped at 3 curses it's 65.3 (damage 33.9, sustain 35.1): R01257 out for **R02012** Deep Grand Tranquil Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration), whose rally +1 stacks with R01949's +2. Curses: `Reduced Faith and Strength`, `Repeated Evasions Lower Damage Negation`, `Reduced Rune Acquisition`. That's 0.7 above the Sealed Urn, but with 4.2 less sustain and a third curse, and the Sealed Urn's curse count is the reason it's the pick. Use the base hammer build on the Urn instead.
- **Curved-sword relics you own don't make any loadout.** `Improved Curved Sword Attack Power` is only on Red standard relics (R01050, R01798), and the only Necklace vessel with a Red-capable normal slot is the Chalice (White). `3+ Curved Swords` is worth ~2% on curved hits after availability. `HP Restoration upon Curved Sword Attacks` (R00601, R01414 Blue; R02131 Green; all deep) loses its slot to rally, the Dex swap or the Dormant Power.

## Unknowns

- How much the Dex swap gains on curved swords (+20% guessed).
- How Trance and Undertaker's moveset work with curved swords. No guide covers them on her **(unverified)**.
- How much a single Dormant Power raises curved-sword drop rates.
- The same base-build unknowns: post-1.03.2 Successive Attacks size, whether max HP copies really stack, Night Invader's real size.
