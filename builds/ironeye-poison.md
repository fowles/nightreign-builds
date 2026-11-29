# Ironeye: Poison Mark

> Generated 2026-11-01 with `uv run scripts/ironeye.py --build poison`; re-run 2026-11-28 on the new relic DB. New relic R02156 (Improved Bow Attack Power) lifts the Chalice to a 52.5 tie for first with only 3 curses, so it replaces the Scadutree Grail as the pick. Re-run 2026-11-28 again with defensive stacking (damage negation, poise and max HP copies now stack and multiply), the data-tool sizes, and vessel colors from the game's chalice table: the Chalice stays the pick at 53.6, now with R00851 (a second `Increased Maximum HP`) in place of R02156, which is one curse more for 1.1 points. Character reference: [characters/ironeye.md](../characters/ironeye.md).

**Goal:** keep the boss poisoned so that every Marking triggers `[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies`. Marking adds 70 poison buildup. On an already-poisoned target it also deals 250 + 0.25% of max HP (wiki.gg). The charged Single Shot, with `[Ironeye] Art Charge Activation Adds Poison Effect`, is the build's second poison source.

**Requirements (enforced by the search):**
- `[Ironeye] +1 additional Character Skill use` (your rule for every Ironeye build)
- the deep heavy-poison Marking effect
- `[Ironeye] Art Charge Activation Adds Poison Effect` (your call: the build is built around the poisoned Single Shot). `Starting armament inflicts poison` is optional. Drop the Art requirement with `--no-art-poison`: the best loadouts then trade the Art poison for R00823 Dark Night of the Fathom and score higher (Forgotten Goblet 62.7 with 7 curses, two of them `Taking Damage` buildups; Ironeye's Goblet 58.6 with 5, also two), at ~25% poison uptime.

Rally (`Partial HP Restoration upon Post-Damage Attacks`) does nothing on a ranged bow build, so it weighs 0. **Arrows count as thrusting counterattacks** when they land during an enemy's attack (confirmed by you), so `HP Restoration upon Thrusting Counterattack` and `[Ironeye] Boosts thrusting counterattacks after executing Art` are now scored (see Model inputs).

## Results

Best loadout per vessel (top 5):

| Vessel | Total | Damage | Sustain | Utility | Penalties | Curses |
|---|---|---|---|---|---|---|
| Ironeye's Chalice | 53.6 | 29.5 | 21.0 | 9.5 | −6.5 | 4 |
| Forgotten Ironeye's Goblet | 52.5 | 19.3 | 26.8 | 14.0 | −7.5 | 5 |
| Ironeye's Urn | 52.5 | 34.9 | 18.1 | 9.5 | −10.0 | 6 |
| Ironeye's Goblet | 50.5 | 11.9 | 34.1 | 9.5 | −5.0 | 3 |
| Scadutree Grail | 49.8 | 25.7 | 13.6 | 12.5 | −2.0 | 1 |

The Chalice now leads by 1.1 points. **I'd play the Ironeye's Chalice:** the top score, 4 curses, and none of its curses builds up status on you. Max-HP copies now stack, so the loadouts that gained most carry two or three of them (R00823, R00851, R00969, R01257). The Urn runs R00914, with `Taking Damage Causes Poison Buildup` and `Poison Buildup When Below Max HP` on a build that already sits in poison clouds, and the Forgotten Goblet runs R01283's `Taking Damage Causes Blood Loss Buildup`. The Ironeye's Goblet trades nearly all its damage for sustain and carries `Taking Damage Causes Frost Buildup`. The Scadutree Grail is the low-curse fallback.

None of the top loadouts carries `Starting armament inflicts poison` alongside the Art poison: the extra slot and the −15% on the starting bow cost more than the uptime it adds in the model. Poison uptime is therefore ~36% (Marking + Art) rather than the ~66% the old weapon-poison loadouts had.

Utility, poise and the Marking-burst size are hand-weighted. The poison model is all guesses (see Model inputs).

## Best: Ironeye's Chalice (Normal R G W / Deep R R G)

**Score 53.6:** damage 29.5, sustain 21.0, utility 9.5, penalties −6.5. Unlock: Ironeye Remembrance quest **(unverified)**. Its slot colors are from the game's chalice table.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01041** Grand Burning Scene | [Duchess] Defeating enemies while Art is active ups attack power *(wasted on Ironeye)*; Attack power increased for each Night Invader defeated; HP Restoration upon Thrusting Counterattack |
| Normal G | **R00066** Polished Tranquil Scene | **[Ironeye] +1 additional Character Skill use**; Dexterity +3 |
| Normal W | **R01911** Grand Burning Scene (Red) | **[Ironeye] Art Charge Activation Adds Poison Effect**; **Attack power up when facing poison-afflicted enemy**; Ultimate Art Auto Charge +3 |
| Deep R | **R00281** Deep Polished Burning Scene | **[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Ironeye)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Poison engine:** Art poison plus Marking, ~36% uptime (guess). About 15 Markings a fight. Poison ticks and Marking bursts add ~20% of your damage, plus +10% vs poisoned (R01911, base tier) × uptime.
- **Damage stack:** Physical Attack Up +4 and +2 multiply, plus Night Invader and Dexterity +3. No evergaol stacks: R00066 carries the +1 skill use instead of R00826.
- **Sustain:** two `Increased Maximum HP` copies (R00851, R01257), which now stack, plus the thrusting-counter heal (base tier), the low-HP team regen and affinity negation.
- **Utility:** Ultimate Art Auto Charge +3, weighted ×1.5 on this build.
- **Curses: 4.** Lower Attack When Below Max HP (−3), Near Death Reduces Max HP (−2), Reduced Rune Acquisition (−1), Reduced Strength and Intelligence (near-free). No `Taking Damage` buildup, no Ultimate Art Charging Impaired.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **3-curse version (52.5, the previous pick):** R02156 Deep Grand Burning Scene (Improved Bow Attack Power; HP restored when using medicinal boluses, etc.; Defeating enemies fills more of the Art gauge) in place of R00851. It drops `Near Death Reduces Max HP` and the second max-HP copy for bow damage and Art gauge on kills. 1.1 points apart, so take it if you'd rather not carry the near-death curse.
- **Other near-ties on the vessel:** 52.3 with R00243 (Physical Attack Up +3 *(curse: Reduced Faith and Strength)*; Improved Affinity Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) and 52.2 with R02188 (Defeating enemies fills more of the Art gauge +1 *(curse: Taking Damage Causes Poison Buildup)*; Increased Maximum Stamina *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Repeated Evasions Lower Damage Negation)*), each in place of R00851. Both add a `Taking Damage Causes Poison Buildup` for less score. Not worth it.

## Alternative: Scadutree Grail (Normal R R R / Deep R R R)

**Score 49.8:** damage 25.7, sustain 13.6, utility 12.5, penalties −2.0. Unlock: 3000 Murk.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R01041** Grand Burning Scene | [Duchess] Defeating enemies while Art is active ups attack power *(wasted on Ironeye)*; Attack power increased for each Night Invader defeated; HP Restoration upon Thrusting Counterattack |
| Normal R | **R01911** Grand Burning Scene | **[Ironeye] Art Charge Activation Adds Poison Effect**; **Attack power up when facing poison-afflicted enemy**; Ultimate Art Auto Charge +3 |
| Normal R | **R00826** Grand Burning Scene | **[Ironeye] +1 additional Character Skill use**; Attack power increased for each evergaol prisoner defeated; Endurance +1 *(stamina: worth 0)* |
| Deep R | **R00281** Deep Polished Burning Scene | **[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R02156** Deep Grand Burning Scene | Improved Bow Attack Power; HP restored when using medicinal boluses, etc.; Defeating enemies fills more of the Art gauge |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Ironeye)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Poison engine:** the same ~36% uptime (Art plus Marking), with +10% vs poisoned (R01911, base tier).
- **Curses: 1.** Near Death Reduces Max HP (−2).
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- Unchanged by the defensive-stacking re-run: it carries one max-HP copy and no negation. The previous Scadutree pick (49.6) had R00243 (Physical Attack Up +3 *(curse: Reduced Faith and Strength)*; Improved Affinity Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) in place of R02156: more damage, two more curses.
- **Ironeye's Urn (52.5)**, unchanged, on the starter vessel: R00156 (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3), R00066 (above), R00911 (**[Ironeye] Art Charge Activation Adds Poison Effect**; Holy Grease in possession at start of expedition; Character Skill Cooldown Reduction +2), R00914 (HP Restoration upon Thrusting Counterattack +1 *(curse: Taking Damage Causes Poison Buildup)*; Attack power up when facing poison-afflicted enemy +1 *(curse: Poison Buildup When Below Max HP)*; Physical Attack Up +3 *(curse: Reduced Damage Negation for Flask Usages)*), **R02108** (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Slowly restore HP for self and nearby allies when HP is low; Improved Damage Negation at Low HP) and R01257 (above). 6 curses, including a `Taking Damage` poison buildup.
- **Forgotten Ironeye's Goblet (52.5, was 51.5):** R00492 Polished Luminous Scene (**[Ironeye] +1 additional Character Skill use**; Holy Attack Power Up +1 *(off-focus)*), R00823 Dark Night of the Fathom (Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low), R01911 (above) / R01826 Deep Grand Luminous Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted on Ironeye)*; Critical hits fill more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; HP Restoration upon Thrusting Counterattack), R01257 (above), R01283 Deep Grand Drizzly Scene (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Physical Attack Up +3 *(curse: Taking Damage Causes Blood Loss Buildup)*; Improved Affinity Damage Negation). 5 curses, one `Taking Damage` buildup (blood loss). Two max-HP and two affinity-negation copies; no Night Invader.
- **Ironeye's Goblet (50.5, was 48.8):** R01911, R00823, R00492 / R00851 (above), R00969 Deep Grand Drizzly Scene ([Duchess] Use Character Skill for Brief Invulnerability *(wasted on Ironeye)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)*), R01530 Deep Grand Luminous Scene (**[Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies**; Improved Stonedigger Sorcery *(off-focus)*; HP Restoration upon Thrusting Counterattack). 3 curses, one `Taking Damage` buildup (frost). Three max-HP copies give it the most sustain (34.1) but only 11.9 damage.

## Gameplay loop

1. Charge Single Shot early: the fully charged Art puts 300 poison on the main arrow and opens the poison window.
2. Mark through the boss while it's poisoned. Each Marking adds 70 more buildup and, on a poisoned target, a ~250 + 0.25% max HP burst. Two charges let you mark, reposition, and mark again.
3. Keep the weak point up for the team's +10% damage, and pop it with arrows. Arrows that land during the boss's attacks are thrusting counters and heal you (2.5% max HP each).
4. Single Shot is also the revive. No loadout carries Ultimate Art Charging Impaired; Art gauge effects are weighted ×1.5 on this build.

## Trade-offs and unknowns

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
| Ultimate Art Charging Impaired | disqualifying | the charged Art delivers poison and revives |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Effects (heavy poison 70 / 250 + 0.25%, Art poison 300, starting-armament poison −15% / 35 buildup, vs-poisoned sizes, Poison & Rot +12% / 20 s)
- https://eldenring.wiki.gg/wiki/Nightreign:Night_of_the_Champion (thrusting-counter heal 2.5% max HP)
- https://vulkk.com/2025/09/17/nightreign-ironeye-build-guide-and-tips/ (Ironeye thrusting-counter boost +20% for 30 s; poison bow is the most cited Ironeye build) and https://www.dexerto.com/elden-ring/best-ironeye-build-in-elden-ring-nightreign-3199036
