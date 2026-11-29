# Guardian: Sustain / Guard Counter / Art Regen

> Re-run 2026-10-31 with `scripts/guardian_sustain.py` (weights, coverage and fight model at the top of the script). Re-checked 2026-11-28 on the new relic DB. Re-run 2026-11-28 with defensive stacking (damage negation, poise and `Increased Maximum HP` copies now multiply instead of counting the highest tier only) and the data-tool sizes ([reference/stacking-data.md](../reference/stacking-data.md)). A second max-HP copy now pays: R01527 joins the Chalice's deep side, and the Chalice rises 109.4 → **112.2**, but with 4 curses instead of 1. The old 1-curse loadout still scores 109.4 and is kept below as the clean option. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the Chalice keeps its relics but drops 112.2 → **110.2** (two `All Resistances Down` now compound to −9, `Rot Buildup When Below Max HP` is −4), so the clean option is only 0.8 behind; `Reduced Damage Negation After Evading` eases from −8 to −5 on Guardian, which brings R00212 into the Forgotten Goblet's and Sealed Urn's best loadouts (Guardian's Goblet and Giant's Cradle already carried it, and gain 1.0 and 3.0). Re-run 2026-11-29 with the joint six-slot local search (it replaced the split normal/deep search): the Chalice is unchanged; the Forgotten Goblet finds a damage-leaning loadout, 104.2 → **105.2**, that drops R00212 again; Guardian's Urn rises 98.7 → 101.9 (R00151 replaces R00901) and Giant's Cradle 97.7 → 97.8 (R00969 replaces R01755). Rules from CLAUDE.md:
> - Attack buffs stack and multiply.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken.
> - Damage and sustain share one scale: 0.4 points per 1% of total damage or of effective HP.
> - Scores are split into damage / sustain / utility / penalties.
> - Stamina is worth 0.
> - Meta anchors: Night Invader ≈ +20% damage. Rally is non-negotiable, and the script flags any loadout without it; every vessel's top loadouts carry it.
> - Post-1.03 sizes from eldenring.wiki.gg: `Physical Attack Up` 4/5/6/10.5/12%, `Improved Guard Counters` 18/25/29% (base tier from the data tool, `reference/stacking-data.md`).
>
> **Changes in this run:**
> - **Search fix (earlier, now superseded):** normal- and deep-slot triples were shortlisted by their own score. That credits base rally in full even when the other side carries a better copy (rally doesn't stack), so the shortlist filled with rally triples and dropped strong rally-less ones. The biggest casualty was **R00823** Dark Night of the Fathom in the Chalice's white slot. That run shortlisted triples with and without rally separately, and the Chalice rose from 104.1 (3 curses) to **109.4 (1 near-free curse)**. The search is now a joint six-slot local search (see Assumptions), which doesn't rank the sides separately at all.
> - **`Reduced Damage Negation After Evading` is bad (−5 on Guardian).** It used to be −0.5, then −8 in this run; the shared curse table (2026-11-29) makes it disqualifying for every build except Guardian, who blocks rather than dodges, at −5. A mistimed dodge outside Steel Guard still costs extra damage (+45% damage taken right after it). `Repeated Evasions Lower Damage Negation` stays near-free (−0.5). At −8 this knocked out R00212 (rally +2 / thrust heal +1), which carries both curses; at −5 it's back in several vessels' best loadouts, though not the Chalice's.
> - **Earlier this session: multiplicative sustain.** Max HP, heals and negation multiply. Rally is a heal of 1.5 / 1.875 / 2.025 max-HP bars per fight. Reduced Vigor and Arcane lowers max HP by 5% (guess) inside the product.
>
> | Model input | Value | Note |
> |---|---|---|
> | Damage coverage: all / guard_counter / skill / crit | 1.0 / 0.35 / 0.05 / 0.03 | all but "all" are guesses |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | guess |
> | Fight HP budget | 3.0 max-HP bars | guess |
> | Ally factor | 0.5 per ally, 2 allies | guess. Team effects add on top of the self product. |
>
> Character reference: [characters/guardian.md](../characters/guardian.md). Low-curse variants: [guardian-guard-tank.md](guardian-guard-tank.md).

**Goal:** halberd + greatshield tank. Stay healthy through long Deep of Night fights, hit hard with guard counters, and keep Wings of Salvation (Ultimate Art) coming back often.

Best loadout per vessel (all carry rally):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Guardian's Chalice | 110.2 | 20.0 | 83.7 | 20.0 | −13.5 |
| Forgotten Guardian's Goblet | 105.2 | 27.9 | 80.3 | 9.0 | −12.0 |
| Guardian's Urn | 101.9 | 17.9 | 71.6 | 20.0 | −7.5 |
| Sealed Guardian's Urn | 100.1 | 20.2 | 77.9 | 18.0 | −16.0 |
| Guardian's Goblet | 99.4 | 11.8 | 92.1 | 9.0 | −13.5 |
| Giant's Cradle Grail | 97.8 | 7.0 | 99.8 | 9.0 | −18.0 |
| Soot-Covered Guardian's Urn | 97.0 | 28.7 | 62.3 | 18.0 | −12.0 |
| Decrepit Guardian's Goblet | 96.5 | 35.9 | 58.5 | 18.0 | −15.9 |
| Sacred Erdtree Grail | 95.7 | 29.7 | 56.0 | 22.0 | −12.0 |
| Scadutree Grail | 94.7 | 21.1 | 69.1 | 9.0 | −4.5 |
| Spirit Shelter Grail | 90.4 | 28.7 | 54.7 | 20.0 | −13.0 |

Utility (Art gauge, cooldowns), poise, aggro and flat curse penalties are still hand-weighted.

## Best: Guardian's Chalice (Normal B Y W / Deep R B Y)

**Score 110.2:** damage 20.0, sustain 83.7, utility 20.0, penalties −13.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R01922** Witch's Brooch | [Guardian] Slowly restores nearby allies' HP while Art is active; [Guardian] Successful guards send out shockwaves while ability is active; Vigor +3 |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal W | **R00823** Dark Night of the Fathom (Blue) | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep B | **R00306** Deep Polished Drizzly Scene | HP Recovery From Successful Guarding; Physical Attack Up +3 *(curse: All Resistances Down)* |
| Deep Y | **R01527** Deep Grand Luminous Scene | [Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Successful guarding fills more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; Increased Maximum HP *(curse: All Resistances Down)* |

- **Curses: 4.** `Repeated Evasions Lower Damage Negation` is near-free (it only kicks in on chained dodges). `Rot Buildup When Below Max HP` (−4) is the below-max-HP variant, which CLAUDE.md prefers over `Taking Damage` buildup for a blocker; rally and the regens keep you topped up. **`All Resistances Down` is carried twice** (R00306 and R01527): status buildup lands faster, and the shared table treats the copies as compounding (−3 for one, −9 for two). Whether they really compound in game is **(unverified)**.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Why it changed:** `Increased Maximum HP` copies now multiply, so R01527's copy adds a second +10% on top of R00823's, and R00306 adds `Physical Attack Up +3` for damage. Together they beat the old R00437 / R01755 / R00211 deep side by 0.8 points, despite three more curses (2.8 before the doubled `All Resistances Down` started compounding).
- **Loop:**
  - Steel Guard through combos. Each block heals (R00306's guard heal), charges the Art gauge (R01527), and sends out a shockwave.
  - Rally +2 turns every counter into healing. Two max-HP copies, continuous regen and a low-HP regen sit on top.
  - Damage comes from Night Invader scaling (≈×1.2 over the run), `Physical Attack Up +3` and shockwaves. It has no Improved Guard Counters.
  - The Art gauge charges from blocking and Auto Charge +3. Wings of Salvation revives and heals the team, and the whirlwind gives allies +12% damage negation; R01527 adds team negation on the skill.
- **Trade-offs:**
  - Lots of sustain (83.7) and modest damage (20.0), for 4 curses including a doubled `All Resistances Down`.
  - **Clean option (109.4, 1 near-free curse), the previous pick:** **R00437** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Successful guarding fills more of the Art gauge) in deep R, **R01755** Deep Grand Drizzly Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Defeating enemies fills more of the Art gauge; Improved Sleep Resistance +1 *(status resistance, scored 0)*) in deep B, and **R00211** Deep Polished Luminous Scene (HP Recovery From Successful Guarding; HP Restoration upon Thrusting Counterattack) in deep Y. Damage 15.0, sustain 74.9, utility 21.0, penalties −1.5. Its only curse, Reduced Faith and Strength, costs a little Strength on a halberd. Take this if you'd rather not carry the resistance and rot curses: it gives up only 0.8 points, well inside the guesses, so it's a coin flip.
  - **Near-tie (110.1, 4 curses):** **R01105** Deep Grand Drizzly Scene (HP Recovery From Successful Guarding; HP Restoration upon Great Spear Attacks *(off-weapon, scored 0)*; Improved Affinity Damage Negation +1 *(curse: Taking Damage Causes Poison Buildup)*) in place of R00306: sustain 88.6, damage 15.0. The shared table scores `Taking Damage Causes Poison Buildup` at −6 for melee, but it's an on-hit buildup curse, and whether blocked chip damage triggers it is unknown, so it's not the pick for a blocker.
  - **Near-tie (109.9, 4 curses):** R00715 Deep Polished Drizzly Scene (HP Recovery From Successful Guarding; Improved Fire Damage Negation +1 *(curse: Reduced Flask HP Restoration)*) in place of R00306 trades `Physical Attack Up +3` and one `All Resistances Down` for fire negation.
  - **Near-tie (108.7, 2 near-free curses):** R00162 in deep R with **R01318** Deep Grand Drizzly Scene (Successful guarding fills more of the Art gauge; Improved Frenzied Flame Incantations *(out of focus)*; Improved Affinity Damage Negation +1 *(curse: Reduced Dexterity and Faith)*) in deep B and R00211 in deep Y.
  - **Damage near-tie (108.3, 3 curses):** R00437 in deep R, R00306 in deep B, and **R01201** Deep Grand Luminous Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Improved Flail Attack Power *(off-focus, scored 0)*; Improved Physical Damage Negation +1 *(curse: Near Death Reduces Max HP)*) in deep Y. Damage 20.0.

## Alternative: Forgotten Guardian's Goblet (Normal G B B / Deep R B W)

**Score 105.2:** damage 27.9, sustain 80.3, utility 9.0, penalties −12.0.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(out of focus)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01922** Witch's Brooch | [Guardian] Slowly restores nearby allies' HP while Art is active; [Guardian] Successful guards send out shockwaves while ability is active; Vigor +3 |
| Deep R | **R00437** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Successful guarding fills more of the Art gauge |
| Deep B | **R00306** Deep Polished Drizzly Scene | HP Recovery From Successful Guarding; Physical Attack Up +3 *(curse: All Resistances Down)* |
| Deep W | **R01257** Deep Grand Tranquil Scene (Green) | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Curses: 5.** `Lower Attack When Below Max HP` (−5) is the expensive one: damage drops whenever you're not topped up, so lean on rally and the regen to stay full. `All Resistances Down` (−3, one copy), `Reduced Rune Acquisition` (−1) and two Strength stat curses (`Reduced Faith and Strength`, `Reduced Strength and Intelligence`, −1.5 each, partly offset by R01101's Strength +2) round it out.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Why it changed:** the joint six-slot search found it; the old split search ranked each side's triples on their own and missed it. The previous pick (R01284 in the green slot; R00851, R00212 and R01527 deep) still scores 104.2: more sustain (99.3) but damage 9.4.
- **Loop:** block for guard heals (R00306), Art gauge (R00437) and shockwaves; rally +2 turns counters into HP, with two `Increased Maximum HP` copies, continuous regen and a low-HP regen on top. Damage comes from Night Invader scaling, `Physical Attack Up +3` and `+4`, and shockwaves. No Auto Charge, so the Art comes back more slowly than on the Chalice (utility 9.0 vs 20.0).
- **Trade-offs:** 5.0 points below the Chalice, and it needs 4 Sovereign Sigils to unlock. Use it only if you don't have the Chalice.
  - **Sustain-leaning near-tie (104.3, 5 curses):** **R01284** Grand Tranquil Scene ([Wylder] Art gauge greatly filled when ability is activated *(wasted on Guardian)*; HP Recovery From Successful Guarding; Fire Damage Negation Up) in the green slot, with **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.), **R00969** Deep Grand Drizzly Scene ([Duchess] Use Character Skill for Brief Invulnerability *(wasted on Guardian)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)*) and **R01527** Deep Grand Luminous Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Successful guarding fills more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; Increased Maximum HP *(curse: All Resistances Down)*) on the deep side. Sustain 105.8, damage 7.0, penalties −19.5; it carries `Taking Damage Causes Frost Buildup`, and whether blocked chip damage triggers it is unknown.
  - **Clean near-tie (103.8, 4 stat-leaning curses):** the same loadout with **R00531** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)*) in place of R01257. Damage 27.9, sustain 73.4, penalties −6.5: it swaps the max-HP copy and affinity negation for rally +1 and drops `Lower Attack When Below Max HP` and `Reduced Rune Acquisition`. Worth taking if you'd rather not lose damage below full HP.
  - The previous 1-curse Chalice deep side (R00437, R01755, R00211, with R01101 in the green slot) still scores 101.9 here.

## Assumptions and unknowns

- **Search:** a joint six-slot local search (greedy seeds, then the best single- and two-slot swaps across both sides, every candidate scored exactly). It isn't proven optimal.
- **Curse penalties** come from the shared melee table (`scripts/scoring/curses.py`); this config only overrides stat curses, `Near Death`, `Repeated Evasions` and `Reduced Damage Negation After Evading`. That last one is −5 here, a Guardian exception (blocks rather than dodges); it's disqualifying on every other build. The +45% damage-taken figure is from the shared table; how often a Guardian eats it is a guess.
- **Multiplicative sustain** assumes heals restore a share of max HP. Whether flasks do (so the whole budget scales with max HP) is **(unverified)**. If flasks heal a fixed amount, max HP is somewhat overvalued.
- **Damage and sustain still add to each other.** Within each side, effects compound, so a loadout that piles into one side gets increasing returns. That's part of why the top loadouts lean into sustain. A damage × eHP model would favor balance more. It isn't in CLAUDE.md.
- **Sizes:** `Increased Maximum HP` is +10% per copy (data tool). That copies of it, of damage negation and of poise stack and multiply is a community annotation in the data tool **(unverified)**; if they don't, the clean 109.4 loadout is the pick again. Heal amounts per fight (about 60 blocks, 10 thrust counters, the regens) are guesses. The Vigor curse at −5% max HP is a guess.
- **Post-1.03 sizes:** `Physical Attack Up` and `Improved Guard Counters` come from eldenring.wiki.gg. The guard-counter tier labels are inferred **(unverified)**.
- **Guard counter HP boost** is still scored as a guessed 18%.
- **Rally** tiers are scored as highest-only. wiki.gg says +1 and +2 stack with each other **(unverified)**.
- **Night Invader effect:** about +20% damage per CLAUDE.md. Copies are assumed not to stack **(unverified)**.
- **Stamina is unweighted** (CLAUDE.md).
- **Excluded curses:** `Taking Damage Causes Death / Sleep / Madness Buildup` are disqualifying (−1000) for melee. `Ultimate Art Charging Impaired` is no longer excluded: it costs −3 (−15% Art gauge gain), so R00467 Deep Polished Drizzly Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: Ultimate Art Charging Impaired)*) shows up in near-ties at about 108 but in no best loadout. `Taking Damage Causes Poison / Rot Buildup` is −6 and Blood Loss / Frost −8; for a blocker these are still risky if chip damage triggers them **(unverified)**.
- **Chalice unlock:** needs Guardian Remembrance 2. You own Remembrance 3 and 4 relics, so it should be unlocked.
