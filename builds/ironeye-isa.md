# Ironeye: Initial Standard Attack Stack

> Generated 2026-11-01 with `uv run scripts/ironeye.py --build isa --min-isa 4`; re-run 2026-11-28 on the new relic DB. New ISA relics R01937 and R02091 put the Sealed Ironeye's Urn on top at 40.0, 0.1 ahead of the Ironeye's Goblet, and give curse-free swaps; the copies table's 0- and 2-copy rows rise to 50.8 / 47.7. Re-run 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply) and the data-tool sizes ([reference/stacking-data.md](../reference/stacking-data.md)): the 4-ISA loadouts are unchanged (they carry one copy of each defensive family at most), but the sustain-heavy low-ISA rows rise (0 copies 50.8 → 57.2) and at 5 copies the Sealed Urn now leads (31.4). Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the 4-ISA picks are unchanged (their only curse is a stat curse), but `Lower Attack When Below Max HP` drops to −1 on ranged builds, so the R01257 loadouts rise: the Forgotten Goblet now leads at 3 copies (46.5) and the 0- and 2-copy rows reach 60.2 / 52.7. Character reference: [characters/ironeye.md](../characters/ironeye.md).

**Goal:** stack `Improved Initial Standard Attack` (ISA: "damage of first light attack in a chain +15%", wiki.gg) and play a tap-fire bow, so most of your arrows open a fresh chain. **ISA copies stack** (confirmed by you) and multiply like other attack buffs: 4 copies = ×1.75 on chain-opening arrows.

**Requirements (enforced by the search):**
- `[Ironeye] +1 additional Character Skill use` (your rule for every Ironeye build)
- at least N ISA copies (`--min-isa N`)

Rally does nothing on a ranged bow build, so it weighs 0. **Arrows count as thrusting counterattacks** (confirmed by you), so `HP Restoration upon Thrusting Counterattack` now scores as a heal (2.5% max HP per counter hit, ~15 a fight, guess).

**Open question:** how long you have to pause between shots to reset the chain. Ironeye's bow light attacks are a four-shot chain (wiki.gg). The model assumes 60% of your arrows open a chain. Measure it in the training area.

## How many copies?

Best vessel at each ISA floor:

| ISA floor | Vessel | Total | Damage | Sustain | Curses |
|---|---|---|---|---|---|
| none (0 ISA picked) | Forgotten Ironeye's Goblet | 60.2 | 16.4 | 45.2 | 7 |
| 2 | Forgotten Ironeye's Goblet | 52.7 | 24.6 | 26.5 | 4 |
| 3 | Forgotten Ironeye's Goblet | 46.5 | 32.2 | 12.8 | 4 |
| **4** | **Sealed Ironeye's Urn** | **40.0** | **26.7** | **9.3** | **1** |
| 5 | Sealed Ironeye's Urn | 31.4 | 20.7 | 11.7 | 1 |
| 6 | — | — | — | — | impossible: the mandatory +1 skill relic has no ISA |

At 3 copies the Forgotten Goblet leads the Ironeye's Goblet 46.5 to 44.1, with 4 curses against 1 (it was 44.5 before the shared curse table cut `Lower Attack When Below Max HP` to −1 on ranged builds). At 4 copies the Ironeye's Goblet and the Forgotten Goblet both score 39.9; at 5 the two Goblets tie at 30.9, 0.5 behind the Sealed Urn (which adds R02067 Grand Luminous Scene: **Improved Initial Standard Attack**; Vigor +3; Mind +2, in place of R00156). The 0-copy row stacks three `Increased Maximum HP` copies (R00823, R01257, R00969) and two physical negation +2 copies (R01191, R00969), which now multiply; that's where its 45.2 sustain comes from, and why it carries 7 curses, including `All Resistances Down` and `Taking Damage Causes Frost Buildup`. The 2-copy row carries R01257's three curses plus R01171's.

**Why the model doesn't stack ISA by itself:** one ISA copy is +15% on the ~45% of your damage that opens a chain, about +6.75% overall. `Physical Attack Up +3/+4` (+10.5/12%) covers every physical hit. None of your deep ISA relics also carries Physical Attack Up, so every ISA copy displaces a bigger physical buff. ISA catches up only if nearly every arrow opens a chain. At a 90% first-shot share (checked in the script before the 2026-11-01 update, under the old highest-tier-only defense rule), the 4-ISA Goblet scored 45.8 against 47.0 for the best unconstrained loadout. Now that max HP and negation copies multiply, the unconstrained loadout leans on sustain instead, and the gap is wider.

**4 copies on the Ironeye's Goblet carries 29.9 damage** (against 16.4 for the unconstrained loadout; only the 3-copy Forgotten Goblet, 32.2, has more) with one curse; its only sustain is the thrusting-counter heal. The Sealed Urn trades 3.2 of that damage for flask healing and poise and comes out 0.1 ahead. Three copies plus R00823 is the balanced version (below).

## Best: Sealed Ironeye's Urn (Normal G G Y / Deep B B R), 4 ISA

**Score 40.0:** damage 26.7, sustain 9.3, utility 7.0, penalties −3.0. Unlock: 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01916** Grand Tranquil Scene | Improved Stance-Breaking when Two-Handing *(out of focus)*; **Improved Initial Standard Attack**; Poise +3 *(hand-weighted)* |
| Normal G | **R00066** Polished Tranquil Scene | **[Ironeye] +1 additional Character Skill use**; Dexterity +3 |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R01171** Deep Grand Drizzly Scene | HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Intelligence and Dexterity)*; **Improved Initial Standard Attack**; Improved Frost Resistance *(hand-weighted 0)* |
| Deep B | **R02091** Deep Grand Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Ironeye)*; Improved Flask HP Restoration; **Improved Initial Standard Attack** |
| Deep R | **R01937** Deep Polished Burning Scene | **Improved Initial Standard Attack**; Improved Giants' Flame Incantations *(out of focus)* |

- **ISA copies: 4** → chain-opening arrows ×1.75.
- **Damage:** ISA, Night Invader and Dexterity +3. No evergaol stacks: R00066 carries the +1 skill use instead of R00826.
- **Sustain:** the thrusting-counter heal, flask HP restoration and Poise +3.
- **Curses: 1.** Reduced Intelligence and Dexterity (−3): Dex is Ironeye's A stat, so this one costs real damage. R00237 Deep Polished Drizzly Scene (**Improved Initial Standard Attack**; Holy Damage Negation Up) in place of R01171 is curse-free at 37.4; it gives up the counter heal.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- R01233 (below) in place of R01937 ties at 40.0.

### Tie: Ironeye's Goblet (Normal R B Y / Deep R B Y), 4 ISA

**Score 39.9:** damage 29.9, sustain 6.0, utility 7.0, penalties −3.0. Unlock: Small Jar Bazaar, 1200 Murk. More damage, less sustain; the Forgotten Goblet scores the same with R00568 Deep Polished Tranquil Scene (Speckled Hardtear in possession at start of expedition; **Improved Initial Standard Attack**) in place of R01937.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00826** Grand Burning Scene | **[Ironeye] +1 additional Character Skill use**; Attack power increased for each evergaol prisoner defeated; Endurance +1 *(stamina: worth 0)* |
| Normal B | **R00499** Polished Drizzly Scene | **Improved Initial Standard Attack**; Dexterity +3 |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01937** Deep Polished Burning Scene | **Improved Initial Standard Attack**; Improved Giants' Flame Incantations *(out of focus)* |
| Deep B | **R01171** Deep Grand Drizzly Scene | HP Restoration upon Thrusting Counterattack +1 *(curse: Reduced Intelligence and Dexterity)*; **Improved Initial Standard Attack**; Improved Frost Resistance *(hand-weighted 0)* |
| Deep Y | **R00577** Deep Polished Luminous Scene | [Executor] Slowly Restore HP upon Ability Activation *(wasted on Ironeye)*; **Improved Initial Standard Attack** |

- **ISA copies: 4.** **Curses: 1** (Reduced Intelligence and Dexterity, −3). **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Sustain:** the thrusting-counter heal only. R02091 (above) in place of R01171 is curse-free at 38.2.
- New R01937 replaces the previous pick R01233 Deep Grand Burning Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(out of focus)*; HP Recovery From Successful Guarding *(out of focus)*; **Improved Initial Standard Attack**) at the same score: neither has anything else in focus.

## Alternative: Ironeye's Goblet with 3 ISA + R00823

**Score 44.1:** damage 22.2, sustain 17.9, utility 7.0, penalties −3.0. Same vessel and deep side as the 4-ISA Goblet. Swap R00499 for:

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |

- **ISA copies: 3** (×1.52). **Curses: 1** (Reduced Intelligence and Dexterity, on R01171). With R02091 in place of R01171 it's curse-free at 42.0. **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Forgotten Ironeye's Goblet** (Normal Y B R / Deep Y G W) scores 46.5 at 3 copies (R00156, R00499, R00826 / R00577, R01257, R01171), the top score at this floor and 2.4 ahead, with 4 curses: R01257's Lower Attack When Below Max HP, Reduced Rune Acquisition and Reduced Strength and Intelligence, plus R01171's. The extra curses are cheap on a ranged build (penalties −5.5 against −3.0), so take it if you don't mind carrying four. R01257: Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)*.

## Gameplay loop

1. Fire single light shots with a short pause between them, so each arrow opens a new chain and gets the ×1.75.
2. Mark through the target for the team's +10% weak point, then pop it with tap shots.
3. Night Invader (and, on the Goblet, the evergaol stacks) scale everything. Single Shot is your burst and revive.
4. You trade sustained DPS (the faster four-shot chain) for burst per arrow.

## Trade-offs and unknowns

- The 60% first-in-chain share is a playstyle guess. Bow DPS lost to pausing isn't modeled.
- Several ISA relics carry out-of-focus effects (Giants' Flame Incantations on R01937, two-handed stance-breaking on R01916, the heavy-poison Marking on R01233), so the ISA copies cost more slot value than their score shows.

## Model inputs

| Input | Value | Note |
|---|---|---|
| Damage slices | arrows 0.75 (60% first in chain, 50% from the starting bow), Single Shot 0.12, Marking bursts 0.08, crits 0.05 | guesses |
| ISA | +15% per copy on first-in-chain arrows; copies multiply | wiki.gg size; stacking confirmed by you |
| Rally | 0 | does nothing for ranged |
| Thrusting-counter heal | 2.5% max HP per counter hit (base, wiki.gg; +1 guessed 3%), 15 counter hits per fight → 0.375 / 0.45 bars | hit count guessed; arrows counting confirmed by you |
| `[Ironeye] Boosts thrusting counterattacks after executing Art` | +20% × 0.4 window uptime × 0.3 counter share on bow damage | guesses; never picked |
| Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | guess |
| Fight HP budget / ally factor | 3.0 bars / 0.5 × 2 allies | guess |
| Curses | shared table, ranged column: `Taking Damage` buildups −1.5, `When Below Max HP` curses −1, Ultimate Art Charging Impaired −3 | `scripts/scoring/curses.py`; stat curses, Near Death and Repeated Evasions from the Ironeye config |

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:Effects (ISA +15% on the first light attack in a chain)
- https://eldenring.wiki.gg/wiki/Ironeye (bow light attacks are a four-shot chain)
- https://eldenring.wiki.gg/wiki/Nightreign:Night_of_the_Champion (thrusting-counter heal 2.5% max HP)
