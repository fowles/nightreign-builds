# Ironeye: Weapon-Switch Affinity

> Generated 2026-11-01 with `uv run scripts/ironeye.py --build affinity`; re-run 2026-11-28 on the new relic DB. New relic R02075 (Physical Attack Up +3; Flask Also Heals Allies) lifts the Forgotten Goblet from 41.6 to 44.3–45.0, at the cost of a `Taking Damage Causes Rot Buildup` curse. Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply), the data-tool sizes, and vessel colors from the game's chalice table: the Forgotten Goblet pick is unchanged, but the Decrepit Ironeye's Goblet (deep B B G, not B G G) rises from 38.4 to 43.1 on three max-HP copies and replaces the Ironeye's Goblet as the alternative. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): same pick and alternative, but on a ranged build `Taking Damage` buildups now cost −1.5 and `Lower Attack When Below Max HP` −1, so totals rise (pick 44.3 → 46.8, top 45.0 → 48.0, Decrepit 43.1 → 45.6) and the Chalice and Ironeye's Goblet change deep relics. Character reference: [characters/ironeye.md](../characters/ironeye.md).

**Goal:** build around **R00860 Night of the Lord** (Blue, standard, Heolstor reward). It's the only relic you own with `Switching Weapons Adds an Affinity Attack`. Swap between two bows often. Each swap adds random-element damage and +10% attack for 10 s.

**Requirements (enforced by the search):**
- `[Ironeye] +1 additional Character Skill use` (your rule for every Ironeye build)
- R00860 Night of the Lord, so a blue or white normal slot

The switch supplies the affinity, so no elemental starting armament is required. One is still scored if a loadout carries it, but none of the top loadouts does. Rally does nothing on a ranged bow build, so it weighs 0. Arrows count as thrusting counterattacks (confirmed by you), so the thrusting-counter heal and Ironeye's post-Art counter boost are scored.

## What Night of the Lord does (wiki.gg)

| Effect | Size | Note |
|---|---|---|
| Switching Weapons Adds an Affinity Attack | +12 random magic/fire/lightning/holy damage for 10 s | read from a page summary, not verbatim **(unverified)** |
| Boosts Attack Power of Added Affinity Attacks | +10% to infusions, weapon buffs and thrown/reusable consumables | verbatim |
| Switching Weapons Boosts Attack Power | +10% damage for 10 s after a swap | verbatim |

## Key finding: affinity buffs aren't worth slots

If the switch affinity is really +12 flat, it adds ~4% to an arrow (assuming ~300 AR, a guess). At 60% swap uptime, that's ~2.4% of your damage. `Improved Affinity Attack Power +2` (+10%) on that slice is worth ~0.1 points. Even if the switch affinity were 5× bigger (`--switch-add 20`), each copy would be worth ~0.5 points. So the search never takes one (you own 34), and the rankings don't change:

Top score per vessel:

| `--switch-add` | Forgotten Goblet | Decrepit Goblet | Ironeye's Chalice | Ironeye's Goblet |
|---|---|---|---|---|
| 4% (default) | 48.0 | 45.6 | 44.7 | 41.5 |
| 10% | 50.1 | 47.3 | 46.7 | 43.6 |
| 20% | 53.6 | 50.1 | 50.0 | 47.1 |

Night of the Lord itself earns ~2.4 points from the +10% switch boost, plus a little from the added affinity. The rest of the build is Physical Attack Up plus sustain. It edges the ISA build (40.0 at 4 copies, 44.1–46.5 at 3) but stays well behind poison (51.0–55.8) in the model.

If the in-game number is much bigger than +12, or turns out to be a percentage, re-run with `--switch-add`.

## Best: Forgotten Ironeye's Goblet (Normal Y B R / Deep Y G W)

**Score 46.8:** damage 26.1, sustain 15.7, utility 10.0, penalties −5.0. Unlock: 4 Sovereign Sigils. This is the #3 loadout on the vessel (tied), 1.2 behind the top score (48.0, below), with 5 curses instead of 7 and one `Taking Damage` buildup instead of two. (The #2, 47.1, is the top loadout with R00914 in place of R02158: also 7 curses, two of them `Taking Damage` buildups.)

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00860** Night of the Lord | **Switching Weapons Adds an Affinity Attack**; **Boosts Attack Power of Added Affinity Attacks**; **Switching Weapons Boosts Attack Power** |
| Normal R | **R00826** Grand Burning Scene | **[Ironeye] +1 additional Character Skill use**; Attack power increased for each evergaol prisoner defeated; Endurance +1 *(stamina: worth 0)* |
| Deep Y | **R01826** Deep Grand Luminous Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted on Ironeye)*; Critical hits fill more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; HP Restoration upon Thrusting Counterattack |
| Deep G | **R02075** Deep Grand Tranquil Scene | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Ironeye)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: Taking Damage Causes Rot Buildup)* |
| Deep W | **R01257** Deep Grand Tranquil Scene (Green) | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Damage stack:** Physical Attack Up +3 / +4 multiply (+24%), plus Night Invader, the evergaol stacks and the +10% switch boost.
- **Sustain:** the thrusting-counter heal (base tier; arrows count, confirmed by you), max HP, affinity negation, and `Flask Also Heals Allies` for the team. No physical negation, unlike the previous version. It carries one max-HP and one negation copy, so the defensive-stacking change leaves its score where it was.
- **Utility:** Ultimate Art Auto Charge +3 and crit Art gauge +1 (hand-weighted).
- **Curses: 5.**
  - Taking Damage Causes Rot Buildup (−1.5), Lower Attack When Below Max HP (−1), Rot Buildup When Below Max HP (−1), Reduced Rune Acquisition (−1). All from the shared curse table's ranged column.
  - Near-free: Reduced Strength and Intelligence (Str C, Int D).
  - `Taking Damage Causes Rot Buildup` is the one on-hit buildup curse. The shared table scores it −6 on melee builds but −1.5 on ranged ones, which take far fewer hits (characters/ironeye.md), and it isn't Death or Sleep. Both rot curses fill the same bar, so expect rot procs on long fights.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Lower-curse versions on the same vessel** (`--max-curses N`): 45.3 with 4 curses (R01975 Deep Polished Luminous Scene: HP Restoration upon Thrusting Counterattack; Magic Damage Negation Up, in place of R01826), 42.8 with 3 (deep R01826 / R02075 / R01430, dropping R01257) and 41.3 with 2 (R01975 / R02075 / R01430). R01430 Deep Grand Burning Scene: HP restored when using medicinal boluses, etc. +1; Improved Flask HP Restoration; Physical Attack Up +3 *(curse: Lower Attack When Below Max HP)*. All of them keep R02075 and its `Taking Damage Causes Rot Buildup`. The 4-curse version is only 1.5 behind and worth considering. The previous version of this file (R00185 / R01257 / R01191, 41.6 under the old curse table, 6 curses) is still available and carries no on-hit buildup.

### Top score: Forgotten Ironeye's Goblet, 48.0 (not recommended)

**Score 48.0:** damage 33.2, sustain 16.8, utility 7.0, penalties −9.0. This is the build file's best loadout. Same normal side and R02075 / R01257 (R01257 now sits in the green slot, R02075 in white). Deep Y becomes:

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Deep Y | **R02158** Deep Grand Luminous Scene | HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Dexterity and Faith)*; Attack power up when facing frostbite-afflicted enemy +1 *(out of focus; curse: Repeated Evasions Lower Damage Negation)*; Physical Attack Up +4 *(curse: Taking Damage Causes Poison Buildup)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R02075** Deep Grand Tranquil Scene (Green) | [Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Ironeye)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: Taking Damage Causes Rot Buildup)* |

- **Damage stack:** Physical Attack Up +4 / +4 / +3 multiply (+39%).
- **Curses: 7.** Reduced Dexterity and Faith (−3, costly: Dex is Ironeye's A stat), Taking Damage Causes Poison Buildup (−1.5), Taking Damage Causes Rot Buildup (−1.5), Lower Attack When Below Max HP (−1), Reduced Rune Acquisition (−1), Repeated Evasions Lower Damage Negation (−0.5, fine: only on chained dodges), Reduced Strength and Intelligence (near-free).
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Why not:** not disqualifying for a ranged build, but it buys 1.2 points with two extra curses, a second on-hit buildup (poison and rot both fill from every hit taken) and a Dex curse. The cheaper ranged curse costs widened the gap from 0.7, but it's still small next to the guesses in the model, so take the 46.8. If you don't mind the extra buildup, the 48.0 is a fair pick.

## Alternative: Decrepit Ironeye's Goblet (Normal B B G / Deep B B G)

**Score 45.6:** damage 10.5, sustain 41.1, utility 2.0, penalties −8.0. Its deep colors are now from the game's chalice table (B B G; wiki.gg had B G G). It was 38.4 before the defensive-stacking change: it now carries three `Increased Maximum HP` copies (R00823, R00969, R01257), plus physical +2 and affinity +1 negation, and they all multiply. This is the sustain end of the build, 1.2 behind the pick, with far less damage (no Night Invader, one Physical Attack Up).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R00860** Night of the Lord | **Switching Weapons Adds an Affinity Attack**; **Boosts Attack Power of Added Affinity Attacks**; **Switching Weapons Boosts Attack Power** |
| Normal G | **R00066** Polished Tranquil Scene | **[Ironeye] +1 additional Character Skill use**; Dexterity +3 |
| Deep B | **R00538** Deep Polished Drizzly Scene | Max HP increased for each great enemy defeated at a Great Church.; HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Dexterity and Faith)* |
| Deep B | **R00969** Deep Grand Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Ironeye)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Damage stack:** Physical Attack Up +4, Dexterity +3 and the +10% switch boost. No Night Invader: the vessel has no yellow slot for R00156.
- **Sustain:** three max-HP copies, physical +2 and affinity +1 negation, the thrusting-counter heal +1, continuous regen and the low-HP team regen.
- **Curses: 6.** Reduced Dexterity and Faith (−3, costly: Dex is A), Taking Damage Causes Frost Buildup (−1.5), Lower Attack When Below Max HP (−1), Rot Buildup When Below Max HP (−1), Reduced Rune Acquisition (−1), Reduced Strength and Intelligence (near-free). One on-hit buildup (frost); mild on a ranged build, as above.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **5-curse version (45.2):** swap R00538 for **R01719** Deep Grand Drizzly Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Ironeye)*; HP Restoration upon Thrusting Counterattack; Rune discount for shop purchases while on expedition). It drops the Dex curse for the base-tier counter heal and loses the Great Church max HP. Worth taking: 0.4 points for a −3 Dex curse is noise.
- **Other vessels:** Ironeye's Chalice (44.7: R01041, R00066, R00860 / R00851, R01430, R01257; 5 curses, no `Taking Damage` buildup; R01430 replaces R00243 and its `Taking Damage Causes Poison Buildup`, since a second `Lower Attack When Below Max HP` now costs only −1) and Ironeye's Goblet (41.5: the pick's normal side plus R01430, R00969, R02158; 6 curses including two `Taking Damage` buildups, frost and poison; R01430 replaces R00851) follow. The previous Ironeye's Goblet alternative (R00851 / R00449 / R01191, 3 curses, no `Taking Damage` curse) is no longer its top loadout.

## Gameplay loop

1. Carry two bows (the starting bow plus a found one; a Dormant Power for Bows is neutral) and swap every ~10 s, so the +10% attack and the added affinity stay up (60% uptime assumed).
2. The added random element hits weak points across the four elements, so you never need an infusion that matches the boss.
3. Mark, pop the weak point, and charge Single Shot as usual.

## Trade-offs and unknowns

- **The switch-affinity size is unverified** and drives the "affinity buffs are worthless" finding. Check it in game: watch the damage numbers on a dummy right after a swap.
- **Swap uptime of 60% is a guess.** At lower uptime both switch effects lose value in proportion.
- Does swapping interrupt your bow chain or cost DPS? Not modeled.
- Whether `Boosts Attack Power of Added Affinity Attacks` applies to the switch affinity is assumed, not confirmed. wiki.gg lists infusions, weapon buffs and consumables.

## Model inputs

| Input | Value | Note |
|---|---|---|
| Damage slices | arrows 0.70 (20% first in chain, 60% from the starting bow, 40% of found-bow damage elemental), Single Shot 0.12, Marking bursts 0.10, crits 0.05, melee 0.03 | guesses |
| Switch uptime | 0.6 | guess |
| Switch affinity | +4% damage while up (+12 flat on ~300 AR), split evenly across the four elements | `--switch-add`; guess |
| Rally | 0 | does nothing for ranged |
| Thrusting-counter heal | 2.5% max HP per counter hit (base, wiki.gg; +1 guessed 3%), 15 counter hits per fight → 0.375 / 0.45 bars | hit count guessed; arrows counting confirmed by you |
| `[Ironeye] Boosts thrusting counterattacks after executing Art` | +20% × 0.4 window uptime × 0.3 counter share on bow damage | guesses; never picked |
| Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | guess |
| Fight HP budget / ally factor | 3.0 bars / 0.5 × 2 allies | guess |
| Curses | shared table, ranged column: `Taking Damage` buildups −1.5, `When Below Max HP` curses −1, Ultimate Art Charging Impaired −3 | `scripts/scoring/curses.py`; stat curses, Near Death and Repeated Evasions from the Ironeye config |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Effects (switch affinity +12 for 10 s, added-affinity +10%, switch boost +10% for 10 s, affinity sizes)
- https://eldenring.wiki.gg/wiki/Nightreign:Night_of_the_Champion (thrusting-counter heal 2.5% max HP)
- https://gamewith.net/eldenring-nightreign/57370 and https://www.pcgamesn.com/elden-ring-nightreign/relics-best (Night of the Lord's effects, Heolstor reward)
