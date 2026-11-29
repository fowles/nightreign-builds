# Ironeye: Poison Mark

> Generated 2026-11-01 with `uv run scripts/ironeye.py --build poison`; re-run 2026-11-28 on the new relic DB. New relic R02156 (Improved Bow Attack Power) lifts the Chalice to a 52.5 tie for first with only 3 curses, so it replaces the Scadutree Grail as the pick. Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply), the data-tool sizes, and vessel colors from the game's chalice table: the Chalice stays the pick at 53.6, now with R00851 (a second `Increased Maximum HP`) in place of R02156, which is one curse more for 1.1 points. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the Chalice stays the pick at 55.8, now with R01430 (Physical Attack Up +3, flask healing) in place of R00851, because a second `Lower Attack When Below Max HP` costs only −1 on a ranged build (was −3); `Ultimate Art Charging Impaired` is −3 instead of disqualifying (no loadout carries it), and the Ironeye's Goblet and Forgotten Goblet change relics. Re-run 2026-11-29 with the joint six-slot local search (greedy seeds, then the best single and two-slot swaps across both sides, scored exactly; not proven optimal), which replaced the split normal/deep search: the Forgotten Ironeye's Goblet finds a sustain loadout (three `Increased Maximum HP` copies, R00823 and R01530) at 56.5 and overtakes the Chalice (55.8, unchanged), which becomes the alternative. Character reference: [characters/ironeye.md](../characters/ironeye.md).

**Goal:** keep the boss poisoned so that every Marking triggers `[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies`. Marking adds 70 poison buildup. On an already-poisoned target it also deals 250 + 0.25% of max HP (wiki.gg). The charged Single Shot, with `[Ironeye] Art Charge Activation Adds Poison Effect`, is the build's second poison source.

**Requirements (enforced by the search):**
- `[Ironeye] +1 additional Character Skill use` (your rule for every Ironeye build)
- the deep heavy-poison Marking effect
- `[Ironeye] Art Charge Activation Adds Poison Effect` (your call: the build is built around the poisoned Single Shot). `Starting armament inflicts poison` is optional. Drop the Art requirement with `--no-art-poison`: the best loadouts then trade the Art poison for Night Invader, evergaol stacks and extra Physical Attack Up copies and score higher (Forgotten Goblet 65.7 with 7 curses, two of them `Taking Damage` buildups; Ironeye's Goblet 59.9 with 7, also two), at ~25% poison uptime.

Rally (`Partial HP Restoration upon Post-Damage Attacks`) does nothing on a ranged bow build, so it weighs 0. **Arrows count as thrusting counterattacks** when they land during an enemy's attack (confirmed by you), so `HP Restoration upon Thrusting Counterattack` and `[Ironeye] Boosts thrusting counterattacks after executing Art` are now scored (see Model inputs).

## Results

Best loadout per vessel (top 5):

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Forgotten Ironeye's Goblet | 56.5 | 14.4 | 37.6 | 9.5 | −5.0 | 5 |
| Ironeye's Chalice | 55.8 | 32.0 | 17.8 | 9.5 | −3.5 | 4 |
| Ironeye's Urn | 55.0 | 34.9 | 18.1 | 9.5 | −7.5 | 6 |
| Ironeye's Goblet | 51.8 | 7.7 | 41.6 | 9.5 | −7.0 | 4 |
| Scadutree Grail | 51.0 | 29.1 | 15.4 | 9.5 | −3.0 | 2 |

The Forgotten Goblet leads by 0.7 points. **It's the pick on score:** three `Increased Maximum HP` copies multiply into the most sustain of the top three (37.6), with 5 curses (−5.0) and one `Taking Damage` buildup (frost). Its damage is low (14.4: no Night Invader, one Physical Attack Up copy). **The Ironeye's Chalice is the alternative**, and the one to take if you'd rather kill faster: twice the damage, 4 near-free curses (−3.5), and none of them builds up status on you. The Urn runs R00914, with `Taking Damage Causes Poison Buildup` and `Poison Buildup When Below Max HP` on a build that already sits in poison clouds. The Ironeye's Goblet trades nearly all its damage for sustain (three max-HP copies) and carries `Taking Damage Causes Madness Buildup`, `Taking Damage Causes Frost Buildup` and `All Resistances Down`; it picked those up because the shared table scores on-hit buildups −1.5 on ranged builds and dropped the old ARD amplify. The Scadutree Grail is the low-curse fallback.

None of the top loadouts carries `Starting armament inflicts poison` alongside the Art poison: the extra slot and the −15% on the starting bow cost more than the uptime it adds in the model. Poison uptime is therefore ~36% (Marking + Art) rather than the ~66% the old weapon-poison loadouts had.

Utility, poise and the Marking-burst size are hand-weighted. The poison model is all guesses (see Model inputs).

## Best: Forgotten Ironeye's Goblet (Normal Y B R / Deep Y G W)

**Score 56.5:** damage 14.4, sustain 37.6, utility 9.5, penalties −5.0. Unlock: 4 Sovereign Sigils (Forsaken Hollows).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00492** Polished Luminous Scene | **[Ironeye] +1 additional Character Skill use**; Holy Attack Power Up +1 *(off-focus)* |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R01911** Grand Burning Scene | **[Ironeye] Art Charge Activation Adds Poison Effect**; **Attack power up when facing poison-afflicted enemy**; Ultimate Art Auto Charge +3 |
| Deep Y | **R01530** Deep Grand Luminous Scene | **[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Improved Stonedigger Sorcery *(off-focus)*; HP Restoration upon Thrusting Counterattack |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00969** Deep Grand Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Ironeye)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)* |

- **Poison engine:** Art poison plus Marking, the same ~36% uptime (guess) as the Chalice. Poison ticks and Marking bursts add ~20% of your damage, plus +10% vs poisoned (R01911, base tier) × uptime.
- **Damage stack:** thin. Physical Attack Up +4 (R01257) is the only attack buff in focus; no Night Invader, no evergaol stacks. Holy Attack Power Up +1 and Improved Stonedigger Sorcery are off-focus filler.
- **Sustain:** three `Increased Maximum HP` copies (R00823, R01257, R00969), which multiply; R00823's continuous HP recovery and low-HP team regen; the thrusting-counter heal (base tier, R01530); physical negation +2 and affinity negation +1. R00823 (+16.2 in the loadout) and R01530 (+15.8) carry it.
- **Utility:** Ultimate Art Auto Charge +3, weighted ×1.5 on this build.
- **Curses: 5.** Lower Attack When Below Max HP (−1), Reduced Rune Acquisition (−1), Reduced Strength and Intelligence (−0.5), Rot Buildup When Below Max HP (−1), Taking Damage Causes Frost Buildup (−1.5, the shared table's ranged value). One `Taking Damage` buildup; no Ultimate Art Charging Impaired.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Ties on the vessel (56.5):** R02048 Grand Luminous Scene (**[Ironeye] +1 additional Character Skill use**; HP Restoration upon Great Spear Attacks; Changes compatible armament's skill to Flaming Strike at start of expedition) or R01891 Grand Luminous Scene (**[Ironeye] +1 additional Character Skill use**; FP Restoration upon Spear Attacks; Strength +2) in place of R00492: only the skill use counts.
- **Damage version (55.4):** the previous Forgotten Goblet loadout, R00156 Polished Luminous Scene (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3), R00941 Grand Drizzly Scene (**[Ironeye] Art Charge Activation Adds Poison Effect**; Fire Grease in possession at start of expedition *(off-focus)*; Strength +1), R00826 Grand Burning Scene (**[Ironeye] +1 additional Character Skill use**; Attack power increased for each evergaol prisoner defeated; Endurance +1) / R00914 Deep Grand Luminous Scene (HP Restoration upon Thrusting Counterattack +1 *(curse: Taking Damage Causes Poison Buildup)*; Attack power up when facing poison-afflicted enemy +1 *(curse: Poison Buildup When Below Max HP)*; Physical Attack Up +3 *(curse: Reduced Damage Negation for Flask Usages)*), R01257 (above), R01283 Deep Grand Drizzly Scene (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Physical Attack Up +3 *(curse: Taking Damage Causes Blood Loss Buildup)*; Improved Affinity Damage Negation). The most damage of any vessel (40.9: Night Invader, evergaol stacks, three Physical Attack Up copies), but 7 curses with two `Taking Damage` buildups (poison and blood loss) plus `Poison Buildup When Below Max HP`. The split normal/deep search kept this one; the joint search found the sustain loadout 1.1 points higher.

## Alternative: Ironeye's Chalice (Normal R G W / Deep R R G)

**Score 55.8:** damage 32.0, sustain 17.8, utility 9.5, penalties −3.5. Unlock: Ironeye Remembrance quest **(unverified)**. Its slot colors are from the game's chalice table. 0.7 points behind the Forgotten Goblet, with more than twice its damage, one fewer curse and no `Taking Damage` buildup: the pick if you'd rather kill fast than outlast.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01041** Grand Burning Scene | [Duchess] Defeating enemies while Art is active ups attack power *(wasted on Ironeye)*; Attack power increased for each Night Invader defeated; HP Restoration upon Thrusting Counterattack |
| Normal G | **R00066** Polished Tranquil Scene | **[Ironeye] +1 additional Character Skill use**; Dexterity +3 |
| Normal W | **R01911** Grand Burning Scene (Red) | **[Ironeye] Art Charge Activation Adds Poison Effect**; **Attack power up when facing poison-afflicted enemy**; Ultimate Art Auto Charge +3 |
| Deep R | **R00281** Deep Polished Burning Scene | **[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R01430** Deep Grand Burning Scene | HP restored when using medicinal boluses, etc. +1; Improved Flask HP Restoration; Physical Attack Up +3 *(curse: Lower Attack When Below Max HP)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Poison engine:** Art poison plus Marking, ~36% uptime (guess). About 15 Markings a fight. Poison ticks and Marking bursts add ~20% of your damage, plus +10% vs poisoned (R01911, base tier) × uptime.
- **Damage stack:** Physical Attack Up +4 and +3 multiply, plus Night Invader and Dexterity +3. No evergaol stacks: R00066 carries the +1 skill use instead of R00826.
- **Sustain:** one `Increased Maximum HP` (R01257), flask HP restoration and the bolus heal (R01430), the thrusting-counter heal (base tier), the low-HP team regen and affinity negation.
- **Utility:** Ultimate Art Auto Charge +3, weighted ×1.5 on this build.
- **Curses: 4.** Lower Attack When Below Max HP ×2 (−1 each, the shared table's ranged value; the same curse twice, on R01430 and R01257), Reduced Rune Acquisition (−1), Reduced Strength and Intelligence (near-free). No `Taking Damage` buildup, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Previous pick (55.6):** R00851 Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Ironeye)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2) in place of R01430. It trades the second `Lower Attack` for `Near Death Reduces Max HP` (−2) and a second max-HP copy (sustain 21.0, damage 29.5). 0.2 points apart: a coin flip.
- **3-curse version (54.5):** R02156 Deep Grand Burning Scene (Improved Bow Attack Power; HP restored when using medicinal boluses, etc.; Defeating enemies fills more of the Art gauge) in place of R01430. It drops the second `Lower Attack` for bow damage and Art gauge on kills. 1.3 points behind; take it if you'd rather carry one fewer curse.
- **Other near-ties on the vessel:** 54.8 with R00243 (Physical Attack Up +3 *(curse: Reduced Faith and Strength)*; Improved Affinity Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) and 54.7 with R02188 (Defeating enemies fills more of the Art gauge +1 *(curse: Taking Damage Causes Poison Buildup)*; Increased Maximum Stamina *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Repeated Evasions Lower Damage Negation)*), each in place of R01430. Both add a `Taking Damage Causes Poison Buildup` for less score. Not worth it.

## Low-curse fallback: Scadutree Grail (Normal R R R / Deep R R R)

**Score 51.0:** damage 29.1, sustain 15.4, utility 9.5, penalties −3.0. Unlock: 3000 Murk.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01041** Grand Burning Scene | [Duchess] Defeating enemies while Art is active ups attack power *(wasted on Ironeye)*; Attack power increased for each Night Invader defeated; HP Restoration upon Thrusting Counterattack |
| Normal R | **R01911** Grand Burning Scene | **[Ironeye] Art Charge Activation Adds Poison Effect**; **Attack power up when facing poison-afflicted enemy**; Ultimate Art Auto Charge +3 |
| Normal R | **R00826** Grand Burning Scene | **[Ironeye] +1 additional Character Skill use**; Attack power increased for each evergaol prisoner defeated; Endurance +1 *(stamina: worth 0)* |
| Deep R | **R00281** Deep Polished Burning Scene | **[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R01430** Deep Grand Burning Scene | HP restored when using medicinal boluses, etc. +1; Improved Flask HP Restoration; Physical Attack Up +3 *(curse: Lower Attack When Below Max HP)* |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Ironeye)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Poison engine:** the same ~36% uptime (Art plus Marking), with +10% vs poisoned (R01911, base tier).
- **Curses: 2.** Near Death Reduces Max HP (−2), Lower Attack When Below Max HP (−1).
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- The previous Scadutree pick (49.8, 1 curse) had R02156 (Improved Bow Attack Power; HP restored when using medicinal boluses, etc.; Defeating enemies fills more of the Art gauge) in place of R01430; the cheaper ranged `Lower Attack` lets R01430's Physical Attack Up +3 overtake it. 50.8 with R00243 (Physical Attack Up +3 *(curse: Reduced Faith and Strength)*; Improved Affinity Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) in place of R00851: more damage, one more curse and an on-hit buildup.
- **Ironeye's Urn (55.0, was 52.5)**, same relics, on the starter vessel: R00156 (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3), R00066 (above), R00911 (**[Ironeye] Art Charge Activation Adds Poison Effect**; Holy Grease in possession at start of expedition; Character Skill Cooldown Reduction +2), R00914 (HP Restoration upon Thrusting Counterattack +1 *(curse: Taking Damage Causes Poison Buildup)*; Attack power up when facing poison-afflicted enemy +1 *(curse: Poison Buildup When Below Max HP)*; Physical Attack Up +3 *(curse: Reduced Damage Negation for Flask Usages)*), **R02108** (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP) and R01257 (above). 6 curses, including a `Taking Damage` poison buildup.
- **Ironeye's Goblet (51.8, was 50.5):** R01911, R00823, R02048 Grand Luminous Scene (**[Ironeye] +1 additional Character Skill use**; HP Restoration upon Great Spear Attacks *(off-focus)*; Changes compatible armament's skill to Flaming Strike at start of expedition) / R01667 Deep Grand Burning Scene ([Ironeye] Improved Vigor and Strength, Reduced Dexterity; HP Recovery From Successful Guarding *(out of focus)*; HP Restoration upon Thrusting Counterattack +1 *(curse: Taking Damage Causes Madness Buildup)*), R00969 Deep Grand Drizzly Scene ([Duchess] Use Character Skill for Brief Invulnerability *(wasted on Ironeye)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)*), R00191 Deep Polished Luminous Scene (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Increased Maximum HP *(curse: All Resistances Down)*). 4 curses: two `Taking Damage` buildups (madness, frost), `Rot Buildup When Below Max HP`, and `All Resistances Down`, which makes them proc sooner. R02048 ties R00492 (above) for the skill-use slot. Three max-HP copies give it the most sustain (41.6) but only 7.7 damage. It took R01667 and R00191 in place of R00851 and R01530 once madness on-hit fell to −1.5 (was −3) and the ARD amplify went away; I wouldn't play it.

## Gameplay loop

1. Charge Single Shot early: the fully charged Art puts 300 poison on the main arrow and opens the poison window.
2. Mark through the boss while it's poisoned. Each Marking adds 70 more buildup and, on a poisoned target, a ~250 + 0.25% max HP burst. Two charges let you mark, reposition, and mark again.
3. Keep the weak point up for the team's +10% damage, and pop it with arrows. Arrows that land during the boss's attacks are thrusting counters and heal you (2.5% max HP each).
4. Single Shot is also the revive. No loadout carries Ultimate Art Charging Impaired; Art gauge effects are weighted ×1.5 on this build.
5. On the Forgotten Goblet, play the long fight: three max-HP copies and Continuous HP Recovery let you keep shooting through chip damage, and the poison engine does a fifth of your damage regardless. On the Chalice, play for kills: Night Invader and two Physical Attack Up copies.

## Trade-offs and unknowns

- **Sustain vs damage.** The Forgotten Goblet wins on score because the model weighs +1% eHP like +1% damage; it carries 14.4 damage against the Chalice's 32.0, plus `Taking Damage Causes Frost Buildup`. If fights run short, or frost procs hurt more than −1.5 suggests, the Chalice is the better play.
- **Poison numbers are guesses.** Uptime per source, poison DoT on bosses, and the ~3%-of-your-fight-damage value per heavy-poison burst (assumes ~25k boss HP and ~8–10k damage from you) all come without a source. If the charged Art keeps a boss poisoned longer than the 15% uptime assumed, Art gauge effects and the Art requirement are worth even more.
- Adding `Starting armament inflicts poison` (R00814, R01188 and others) would raise uptime but costs a slot and 15% damage on the starting bow (wiki.gg). The model doesn't take it.
- Whether attack buffs scale poison damage is unknown. The model adds poison as flat damage with no buffs applied.
- How many arrows per fight land as thrusting counters is a guess (15 for the heal, 30% of arrow damage for the Art boost).

## Model inputs

| Input | Value | Note |
|---|---|---|
| Damage slices | arrows 0.70 (20% first in chain, 70% from the starting bow), Single Shot 0.12, Marking bursts 0.10, crits 0.05, melee 0.03 | guesses |
| Poison uptime per source | weapon 0.55, Marking 0.25, charged Art 0.15; combined as 1 − Π(1 − u) | guesses |
| Poison DoT | 10% of your damage at full uptime | guess |
| Heavy-poison burst | 3% of your fight damage each, ×15 Markings × uptime | guess on wiki.gg's 250 + 0.25% max HP |
| `vs poisoned` / `Poison & Rot in Vicinity` | 10 / 16 / 20% and 12%, × poison uptime | wiki.gg sizes; uptime model |
| Thrusting counters (arrows) | 30% of arrow damage lands as counters; 15 counter hits per fight | guesses; arrows counting confirmed by you |
| `HP Restoration upon Thrusting Counterattack` | 2.5% max HP per counter hit (base, wiki.gg); +1 guessed 3% → 0.375 / 0.45 bars per fight | heal tier, highest only |
| `[Ironeye] Boosts thrusting counterattacks after executing Art` | +20% for 30 s × 0.4 window uptime × 0.3 counter share on bow damage (~+2.4% bow damage) | size Vulkk/GameWith; uptime guess |
| Rally | 0 | does nothing for ranged |
| Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | guess |
| Fight HP budget / ally factor | 3.0 bars / 0.5 × 2 allies | guess |
| Curses | shared table, ranged column: `Taking Damage` buildups −1.5, `When Below Max HP` curses −1, `All Resistances Down` −3, Ultimate Art Charging Impaired −3 | `scripts/scoring/curses.py`; Art Charging Impaired is no longer disqualifying here (−15% Art gauge gain, Fextralife), though the charged Art delivers poison and revives; stat curses, Near Death and Repeated Evasions from the Ironeye config |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Effects (heavy poison 70 / 250 + 0.25%, Art poison 300, starting-armament poison −15% / 35 buildup, vs-poisoned sizes, Poison & Rot +12% / 20 s)
- https://eldenring.wiki.gg/wiki/Nightreign:Night_of_the_Champion (thrusting-counter heal 2.5% max HP)
- https://vulkk.com/2025/09/17/nightreign-ironeye-build-guide-and-tips/ (Ironeye thrusting-counter boost +20% for 30 s; poison bow is the most cited Ironeye build) and https://www.dexerto.com/elden-ring/best-ironeye-build-in-elden-ring-nightreign-3199036
