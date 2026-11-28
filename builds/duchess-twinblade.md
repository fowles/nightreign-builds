# Duchess: Twinblade + Restage

> Run 2026-11-17 with `scripts/duchess_twinblade.py`. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights, curse, Dormant Power and vessel tables at the top of the script. Every vessel was searched with the six-slot cross search (top 80 relics per slot, best 2000 triples per side). Re-checked 2026-11-28 on the new relic DB: both loadouts are unchanged; only the Decrepit Goblet row in the results table moved (71.6 → 71.5, new relic R02003).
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
> | `Increased Maximum HP` | +10% | Guess |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess (engine default) |
> | Fight HP budget | 3.0 max-HP bars | Guess |
> | Ally factor | 0.5 per ally, 2 allies | Guess |
>
> **Deviation from CLAUDE.md:** `Dormant Power Helps Discover Twinblades` scores **+3**, not neutral. The neutral rule assumes the character's default drop pool already fits the build. Duchess's pool is daggers, so this Dormant Power raises the chance the build comes online. Every other Dormant Power, daggers included, scores −8.
>
> Utility (Restage cooldown, Art gauge, FP), poise, `Brief Invulnerability` and flat curse penalties are hand-weighted. Character reference: [characters/duchess.md](../characters/duchess.md).

## Results by vessel

Best rally-carrying loadout per vessel:

| Vessel | Total | Damage | Sustain | Utility | Penalties | Str swap |
|---|---|---|---|---|---|---|
| Duchess' Chalice | 74.3 | 8.0 | 56.0 | 9.8 | +0.5 | no |
| Duchess' Chalice (swap required) | 74.1 | 18.2 | 52.4 | 4.5 | −1.0 | yes |
| Forgotten Duchess' Goblet | 73.1 | 16.4 | 58.7 | 9.5 | −11.5 | no |
| Decrepit Duchess' Goblet | 71.5 | 21.7 | 48.0 | 6.8 | −5.0 | no |
| Sealed Duchess' Urn | 70.9 | 25.6 | 51.5 | 0.8 | −7.0 | yes |
| Duchess' Urn | 70.6 | 13.4 | 56.4 | 0.8 | 0.0 | yes |
| Duchess' Goblet | 69.8 | 22.5 | 53.7 | 9.5 | −15.9 | no |
| Spirit Shelter Grail | 67.9 | 23.5 | 49.9 | 8.5 | −14.0 | no |
| Soot-Covered Duchess' Urn | 67.3 | 20.7 | 49.6 | 8.5 | −11.5 | yes |
| Giant's Cradle Grail | 66.9 | 22.5 | 46.8 | 4.0 | −6.5 | no |
| Scadutree Grail | 66.1 | 9.4 | 60.6 | 0.5 | −4.5 | no |
| Sacred Erdtree Grail | 64.5 | 23.5 | 40.7 | 9.5 | −9.2 | no |

The top three are within about 1 point, which is inside the noise of the guessed inputs. I recommend the Chalice with the Str swap. It's the actual twinblade build: it ties the top score and has more than twice the damage of the score-maximizing version.

**Your twinblade-specific relics mostly don't make the cut.** You own one `Improved Twinblade Attack Power` of each kind (standard R00966, deep R00601) and one `3+ Twinblades` of each kind. At +9% on half the damage, they lose to the Chalice's yellow and white normal slots (Night Invader, the Str swap) and to rally plus `Physical Attack Up +4` in the deep slots.

## Best: Duchess' Chalice, Str swap (Normal B Y W / Deep R B Y)

**Score 74.1:** damage 18.2, sustain 52.4, utility 4.5, penalties −1.0.

| Slot | Relic | Effects (curses attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom (Blue) | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene (Yellow) | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal W | **R00783** Grand Burning Scene (Red) | [Duchess] Improved Vigor and Strength, Reduced Mind; Vigor +3; Strength +3 |
| Deep R | **R00437** Deep Polished Burning Scene (Red) | Partial HP Restoration upon Post-Damage Attacks +2 **[curse: Reduced Faith and Strength]**; Successful guarding fills more of the Art gauge |
| Deep B | **R00222** Deep Polished Drizzly Scene (Blue) | [Duchess] Use Character Skill for Brief Invulnerability; Dormant Power Helps Discover Twinblades |
| Deep Y | **R00185** Deep Polished Luminous Scene (Yellow) | Max HP increased for each great enemy defeated at a Great Church.; Physical Attack Up +3 **[curse: Reduced Damage Negation for Flask Usages]** |

- **Curses: 2.** `Reduced Faith and Strength`: Faith is free, but the Strength loss eats a little of the swap's +24 (the curse's size is unknown). `Reduced Damage Negation for Flask Usages`: mild, but drink away from bosses.
- **Dormant Powers:** Twinblades (R00222). On-build, and the reason this relic beats the other `Brief Invulnerability` copies.
- **Rally:** R00437, at +2.
- **`unverified_effect` flags:** none.
- **Effects that do nothing here:** `Successful guarding fills more of the Art gauge` (she doesn't guard), and the standard swap copy's magnitudes are **(unverified)**: this file assumes the same Str +24 as the deep copies.
- **Strength total:** about +27 Str from R00783 (swap +24, Strength +3), minus the R00437 curse.

## Alternative: same vessel, no Str swap (score-maximizing)

**Score 74.3:** damage 8.0, sustain 56.0, utility 9.8, penalties +0.5.

| Slot | Relic | Effects (curses attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom (Blue) | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene (Yellow) | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal W | **R00871** Grand Tranquil Scene (Green) | Changes compatible armament's skill to Flaming Strike at start of expedition; Vigor +3; Character Skill Cooldown Reduction +3 |
| Deep R | **R01263** Deep Grand Burning Scene (Red) | Max stamina increased for each great enemy defeated at a Great Encampment; Improved Giants' Flame Incantations; Improved Physical Damage Negation +1 **[curse: Reduced Strength and Intelligence]** |
| Deep B | **R00222** Deep Polished Drizzly Scene (Blue) | [Duchess] Use Character Skill for Brief Invulnerability; Dormant Power Helps Discover Twinblades |
| Deep Y | **R01700** Deep Grand Luminous Scene (Yellow) | FP Restoration upon Straight Sword Attacks; Partial HP Restoration upon Post-Damage Attacks +2 **[curse: Reduced Rune Acquisition]**; Improved Gravity Sorcery |

- **Curses: 2** (`Reduced Strength and Intelligence`, `Reduced Rune Acquisition`). **Dormant:** Twinblades. **Rally:** R01700 +2. **Flags:** none.
- Trades the swap and `Physical Attack Up +3` for Restage cooldown (+3), physical negation and Vigor. Five of its effects do nothing here (Flaming Strike on the starting dagger only, stamina, Giants' Flame, Straight Sword FP, Gravity Sorcery). This is a tankier Restage Duchess that happens to carry a twinblade. It isn't really a twinblade build.

## Gameplay loop

1. Run the dagger early. R00222 makes twinblades show up more often. Swap to the first good one, preferably a Str/Dex quality or a bleed twinblade.
2. Open with a long two-handed twinblade chain, then Restage to replay ~3 s of hits. Bleed twinblades get the buildup replayed too.
3. Time Restage as a dodge when something is about to land: its 0.4 s i-frames (R00222) cover you mid-combo.
4. Trade back with rally (+2) after taking a hit, and keep pressure up. R00823's low-HP regen catches the rest.
5. Save Finale (Auto Charge +3 from R00156) for a team reset or a revive.

**Trade-offs:**
- The build relies on drops. Until a twinblade shows up, the Str swap is dead weight and her Mind is 14 lower.
- Damage is modest (+18 points). Most of the score is sustain, as in every melee build here. The twinblade-class effects you own are too small to beat the generic picks.
- Mind −14 shrinks your FP for twinblade weapon skills. FP effects are unweighted beyond utility.

## Unknowns

- How much +24 Str raises twinblade AR (guessed +12%). Run `python3 -I scripts/duchess_twinblade.py --need-str --vessel "Duchess' Chalice"` after changing `STR_SWAP` in the script to test other values.
- The size of `Improved Twinblade Attack Power` (guessed 9%).
- Whether Restage's replay is boosted by the original hits' attack buffs. The model assumes yes.
- The standard swap copy's magnitudes (R00783).
