# Duchess: Twinblade + Restage

> Run 2026-11-17 with `scripts/duchess_twinblade.py`. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights, curse, Dormant Power and vessel tables at the top of the script. Every vessel was searched with the six-slot cross search (top 80 relics per slot, best 2000 triples per side). Re-run 2026-11-28 with defensive stacking (damage negation, poise and `Increased Maximum HP` copies now multiply instead of counting the highest tier only) and the data-tool sizes ([reference/stacking-data.md](../reference/stacking-data.md)). Every score rose. Both Chalice loadouts now stack three or four `Increased Maximum HP` copies plus `Improved Physical Damage Negation +2`, so R00969 replaces R00222 (the Twinblades Dormant Power) and R00851 replaces the old rally relic. The Str-swap pick rises 74.1 → 82.4, and the score-maximizing one 74.3 → 87.1, which no longer ties: the swap now costs 4.7 points. Both carry 4 curses, up from 2.
>
> **Build as I read it:** Duchess starts with her dagger and switches to the first twinblade that drops, two-handing it for long multi-hit chains. Restage replays the last 3 s of hits at 50%, so a fast twinblade combo feeds it well. Dodging, plus the deep `Brief Invulnerability` on Restage, covers her low HP. The deep/standard `[Duchess] Improved Vigor and Strength, Reduced Mind` swap (Str +24) fixes her Str D for Str/Dex twinblades.
>
> **Meta check:** none of the guides I found covers a Duchess twinblade build. They center Restage, bleed, and chain-attack finishers (Twinblade Talisman) ([PC Gamer](https://www.pcgamer.com/games/rpg/elden-ring-nightreign-duchess-build-guide-tips), [Vulkk](https://vulkk.com/2025/09/27/nightreign-duchess-build-guide-and-tips/), [Mobalytics bleed build](https://mobalytics.gg/elden-ring-nightreign/builds/blood-loss-duchess-build)). I found no published size for `Improved Twinblade Attack Power`.
>
> | Model input | Value | Note |
> |---|---|---|
> | Damage coverage: all | 1.0 | Twinblades are physical. Restage replays whatever was dealt |
> | Coverage: twinblade | 0.5 | Guess. Twinblade hits plus Restage's replay of them, × ~0.7 chance a twinblade drops early |
> | Coverage: Restage's own share | 0.2 | Guess. Boosted by `[Duchess] Improved Character Skill Attack Power` (replay 50% → 60% = +20%) |
> | Coverage: weapon skill / crit / initial / affinity | 0.08 / 0.05 / 0.05 / 0.08 | Guess |
> | `[Duchess] Improved Vigor and Strength, Reduced Mind` | +12% on the twinblade share | **Guess.** Str +24 on a Str/Dex twinblade. Vigor +3 and Mind −14 assumed to cancel and not scored |
> | `Improved Twinblade Attack Power` | +9% on the twinblade share | Assumed equal to greatsword's 9% **(unverified)** |
> | `Physical Attack Up` | 4 / 5 / 6 / 10.5 / 12% | wiki.gg, post-1.03 |
> | Night Invader | +20% | CLAUDE.md meta anchor |
> | `[Duchess] Use Character Skill for Brief Invulnerability` | 6 points sustain | Hand-weighted |
> | Rally base / +1 / +2 | 1.5 / 1.875 / 2.025 max-HP bars | CLAUDE.md anchor |
> | `Increased Maximum HP` | +10% per copy; copies multiply | Data tool (1.10×); stacking is a community annotation **(unverified)** |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess (engine default) |
> | Fight HP budget | 3.0 max-HP bars | Guess |
> | Ally factor | 0.5 per ally, 2 allies | Guess |
>
> **Deviation from CLAUDE.md:** `Dormant Power Helps Discover Twinblades` scores **+3**, not neutral. The neutral rule assumes the character's default drop pool already fits the build. Duchess's pool is daggers, so this Dormant Power raises the chance the build comes online. Every other Dormant Power, daggers included, scores −8.
>
> Utility (Restage cooldown, Art gauge, FP), poise, `Brief Invulnerability` and flat curse penalties are hand-weighted. Character reference: [characters/duchess.md](../characters/duchess.md).

## Results by vessel

Best rally-carrying loadout per vessel (score-maximizing run), with the best Str-swap loadout for comparison:

| Vessel | Total | Damage | Sustain | Utility | Penalties | Best with Str swap |
|---|---|---|---|---|---|---|
| Duchess' Chalice | 87.1 | 10.9 | 85.2 | 5.0 | −14.0 | 82.4 |
| Sealed Duchess' Urn | 82.1 | 13.8 | 82.3 | 0.5 | −14.5 | 76.4 |
| Decrepit Duchess' Goblet | 82.0 | 15.3 | 85.5 | 5.3 | −24.0 | 68.8 |
| Duchess' Urn | 81.7 | 8.0 | 89.2 | 0.5 | −16.0 | 79.5 |
| Soot-Covered Duchess' Urn | 74.7 | 18.5 | 70.3 | 0.5 | −14.5 | 72.6 |
| Forgotten Duchess' Goblet | 74.0 | 19.2 | 59.3 | 9.5 | −14.0 | — |
| Duchess' Goblet | 70.7 | 15.9 | 59.3 | 9.5 | −14.0 | 68.5 |
| Scadutree Grail | 70.3 | 12.4 | 63.4 | 0.5 | −6.0 | 70.2 |
| Giant's Cradle Grail | 69.4 | 18.6 | 61.8 | 8.5 | −19.5 | 68.5 |
| Spirit Shelter Grail | 67.9 | 23.5 | 49.9 | 8.5 | −14.0 | — |
| Sacred Erdtree Grail | 64.5 | 23.5 | 40.7 | 9.5 | −9.2 | 62.6 |

— = not in the Str-swap run's vessel list.

With max HP and negation copies multiplying, sustain now dominates: the top four vessels all carry three to five `Increased Maximum HP` copies, and the score-maximizing Chalice beats its Str-swap twin by 4.7 points. I still recommend the Chalice with the Str swap. It's the actual twinblade build, it keeps the same six-slot core, and it has half again the damage (15.9 against 10.9). The Duchess' Urn (79.5) is the closest Str-swap alternative, with 3 curses.

**Your twinblade-specific relics mostly don't make the cut.** You own one `Improved Twinblade Attack Power` of each kind (standard R00966, deep R00601) and one `3+ Twinblades` of each kind. At +9% on half the damage, they lose to the Chalice's yellow and white normal slots (Night Invader, the Str swap) and, in the deep slots, to rally plus stacked max HP and physical negation.

**The Twinblades Dormant Power fell out.** R00222 (`Brief Invulnerability`; Dormant Power Helps Discover Twinblades, scored +3) in place of R00969 scores 79.2 on the Str-swap Chalice: R00969 carries the same `Brief Invulnerability` plus a max-HP copy and physical negation +2, worth more than the Dormant Power even after its two curses. Take R00222 instead if you'd rather have twinblades drop more often and two fewer curses. The previous pick (R00437, R00222, R00185 in the deep slots) re-scores 76.2.

## Best: Duchess' Chalice, Str swap (Normal B Y W / Deep R B Y)

**Score 82.4:** damage 15.9, sustain 75.9, utility 4.5, penalties −14.0.

| Slot | Relic | Effects (curses attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom (Blue) | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene (Yellow) | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal W | **R00783** Grand Burning Scene (Red) | [Duchess] Improved Vigor and Strength, Reduced Mind; Vigor +3; Strength +3 |
| Deep R | **R00851** Deep Grand Burning Scene (Red) | [Revenant] Increased Max FP upon Ability Activation *(wasted on Duchess)*; Increased Maximum HP **[curse: Near Death Reduces Max HP]**; Physical Attack Up +2 |
| Deep B | **R00969** Deep Grand Drizzly Scene (Blue) | [Duchess] Use Character Skill for Brief Invulnerability; Increased Maximum HP **[curse: Rot Buildup When Below Max HP]**; Improved Physical Damage Negation +2 **[curse: Taking Damage Causes Frost Buildup]** |
| Deep Y | **R01700** Deep Grand Luminous Scene (Yellow) | FP Restoration upon Straight Sword Attacks; Partial HP Restoration upon Post-Damage Attacks +2 **[curse: Reduced Rune Acquisition]**; Improved Gravity Sorcery |

- **Curses: 4.** `Near Death Reduces Max HP` (−3) and `Rot Buildup When Below Max HP` (−4) bite only once you're hurt; rally and R00823's regen top you back up. `Taking Damage Causes Frost Buildup` (−6) is an on-hit buildup curse, tolerable on a dodging Duchess who rarely blocks, but frostbite raises the damage you take. `Reduced Rune Acquisition` is mild.
- **Max HP copies: 3** (R00823, R00851, R00969), now multiplying, plus Vigor from R00783.
- **Dormant Powers:** none.
- **Rally:** R01700, at +2.
- **`unverified_effect` flags:** none.
- **Effects that do nothing here:** `[Revenant] Increased Max FP upon Ability Activation`, `FP Restoration upon Straight Sword Attacks`, `Improved Gravity Sorcery`, and the standard swap copy's magnitudes are **(unverified)**: this file assumes the same Str +24 as the deep copies.
- **Strength total:** about +27 Str from R00783 (swap +24, Strength +3). No Strength curse now.
- Near-tie: R00128 Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 **[curse: Reduced Vigor and Arcane]**; Physical Attack Up +4 **[curse: Reduced Intelligence and Dexterity]**) in place of R01700 scores 81.3 with more damage (22.4) and 5 curses.

## Alternative: same vessel, no Str swap (score-maximizing)

**Score 87.1:** damage 10.9, sustain 85.2, utility 5.0, penalties −14.0. Same as the best loadout, with R00813 in the white slot in place of R00783:

| Slot | Relic | Effects (curses attached) |
|---|---|---|
| Normal W | **R00813** Night of the Fathom (Red) | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |

- **Curses: 4** (the same four as above). **Dormant:** none. **Rally:** R01700 +2. **Flags:** none. **Max HP copies: 4.**
- Trades the swap's Str +24 and Vigor for a fourth max-HP copy and team flask healing. This is a tankier Restage Duchess that happens to carry a twinblade. It isn't really a twinblade build.

## Gameplay loop

1. Run the dagger early and swap to the first good twinblade (no Twinblades Dormant Power now; see R00222 above if you want one), preferably a Str/Dex quality or a bleed twinblade.
2. Open with a long two-handed twinblade chain, then Restage to replay ~3 s of hits. Bleed twinblades get the buildup replayed too.
3. Time Restage as a dodge when something is about to land: its 0.4 s i-frames (R00969) cover you mid-combo.
4. Trade back with rally (+2) after taking a hit, and keep pressure up. R00823's low-HP regen catches the rest and clears the below-max-HP curses.
5. Save Finale (Auto Charge +3 from R00156) for a team reset or a revive.

**Trade-offs:**
- The build relies on drops. Until a twinblade shows up, the Str swap is dead weight and her Mind is 14 lower.
- Damage is modest (+16 points). Most of the score is sustain, as in every melee build here, and more so now that max HP and negation copies multiply. The twinblade-class effects you own are too small to beat the generic picks.
- Mind −14 shrinks your FP for twinblade weapon skills. FP effects are unweighted beyond utility.

## Unknowns

- How much +24 Str raises twinblade AR (guessed +12%). Run `uv run scripts/duchess_twinblade.py --need-str --vessel "Duchess' Chalice"` after changing `STR_SWAP` in the script to test other values.
- The size of `Improved Twinblade Attack Power` (guessed 9%).
- Whether Restage's replay is boosted by the original hits' attack buffs. The model assumes yes.
- The standard swap copy's magnitudes (R00783).
- Whether `Increased Maximum HP` and negation copies really stack. The data tool marks them stacking, but that's a community annotation; if they don't, the old picks (R00222's Twinblades Dormant Power, 2 curses) come back.
