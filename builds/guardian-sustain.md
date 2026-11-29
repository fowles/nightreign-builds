# Guardian: Sustain / Guard Counter / Art Regen

> Re-run 2026-10-31 with `scripts/guardian_sustain.py` (weights, coverage and fight model at the top of the script). Re-checked 2026-11-28 on the new relic DB. Re-run 2026-11-28 with defensive stacking (damage negation, poise and `Increased Maximum HP` copies now multiply instead of counting the highest tier only) and the data-tool sizes ([reference/stacking-data.md](../reference/stacking-data.md)). A second max-HP copy now pays: R01527 joins the Chalice's deep side, and the Chalice rises 109.4 → **112.2**, but with 4 curses instead of 1. The old 1-curse loadout still scores 109.4 and is kept below as the clean option. Rules from CLAUDE.md:
> - Attack buffs stack and multiply.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken.
> - Damage and sustain share one scale: 0.4 points per 1% of total damage or of effective HP.
> - Scores are split into damage / sustain / utility / penalties.
> - Stamina is worth 0.
> - Meta anchors: Night Invader ≈ +20% damage. Rally is non-negotiable, and the script flags any loadout without it; every vessel's top loadouts carry it.
> - Post-1.03 sizes from eldenring.wiki.gg: `Physical Attack Up` 4/5/6/10.5/12%, `Improved Guard Counters` 18/25/29% (base tier from the data tool, `reference/stacking-data.md`).
>
> **Changes in this run:**
> - **Search fix:** normal- and deep-slot triples were shortlisted by their own score. That credits base rally in full even when the other side carries a better copy (rally doesn't stack), so the shortlist filled with rally triples and dropped strong rally-less ones. The biggest casualty was **R00823** Dark Night of the Fathom in the Chalice's white slot. The script now shortlists triples with and without rally separately. The Chalice rose from 104.1 (3 curses) to **109.4 (1 near-free curse)**.
> - **`Reduced Damage Negation After Evading` is very bad (−8).** It used to be −0.5. Guardian still dodges outside Steel Guard, and a mistimed dodge then costs extra damage. `Repeated Evasions Lower Damage Negation` stays near-free (−0.5). This knocked out R00212 (rally +2 / thrust heal +1), which carries both curses.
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
| Guardian's Chalice | 112.2 | 20.0 | 83.7 | 20.0 | −11.5 |
| Forgotten Guardian's Goblet | 104.7 | 21.5 | 83.7 | 11.0 | −11.5 |
| Sealed Guardian's Urn | 100.0 | 25.5 | 68.0 | 18.0 | −11.5 |
| Guardian's Urn | 98.7 | 8.0 | 78.2 | 20.0 | −7.5 |
| Guardian's Goblet | 98.4 | 11.8 | 92.1 | 9.0 | −14.5 |
| Decrepit Guardian's Goblet | 98.3 | 28.7 | 65.1 | 20.0 | −15.5 |
| Soot-Covered Guardian's Urn | 97.0 | 22.3 | 63.8 | 18.0 | −7.0 |
| Sacred Erdtree Grail | 95.7 | 29.7 | 56.0 | 22.0 | −12.0 |
| Giant's Cradle Grail | 94.7 | 7.0 | 84.7 | 12.0 | −9.0 |
| Scadutree Grail | 94.7 | 21.1 | 69.1 | 9.0 | −4.5 |
| Spirit Shelter Grail | 92.4 | 28.7 | 54.7 | 20.0 | −11.0 |

Utility (Art gauge, cooldowns), poise, aggro and flat curse penalties are still hand-weighted.

## Best: Guardian's Chalice (Normal B Y W / Deep R B Y)

**Score 112.2:** damage 20.0, sustain 83.7, utility 20.0, penalties −11.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R01922** Witch's Brooch | [Guardian] Slowly restores nearby allies' HP while Art is active; [Guardian] Successful guards send out shockwaves while ability is active; Vigor +3 |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal W | **R00823** Dark Night of the Fathom (Blue) | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep B | **R00306** Deep Polished Drizzly Scene | HP Recovery From Successful Guarding; Physical Attack Up +3 *(curse: All Resistances Down)* |
| Deep Y | **R01527** Deep Grand Luminous Scene | [Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Successful guarding fills more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; Increased Maximum HP *(curse: All Resistances Down)* |

- **Curses: 4.** `Repeated Evasions Lower Damage Negation` is near-free (it only kicks in on chained dodges). `Rot Buildup When Below Max HP` is the below-max-HP variant, which CLAUDE.md prefers over `Taking Damage` buildup for a blocker; rally and the regens keep you topped up. **`All Resistances Down` is carried twice** (R00306 and R01527): status buildup lands faster, and whether two copies compound is unknown.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Why it changed:** `Increased Maximum HP` copies now multiply, so R01527's copy adds a second +10% on top of R00823's, and R00306 adds `Physical Attack Up +3` for damage. Together they beat the old R00437 / R01755 / R00211 deep side by 2.8 points, despite three more curses.
- **Loop:**
  - Steel Guard through combos. Each block heals (R00306's guard heal), charges the Art gauge (R01527), and sends out a shockwave.
  - Rally +2 turns every counter into healing. Two max-HP copies, continuous regen and a low-HP regen sit on top.
  - Damage comes from Night Invader scaling (≈×1.2 over the run), `Physical Attack Up +3` and shockwaves. It has no Improved Guard Counters.
  - The Art gauge charges from blocking and Auto Charge +3. Wings of Salvation revives and heals the team, and the whirlwind gives allies +12% damage negation; R01527 adds team negation on the skill.
- **Trade-offs:**
  - Lots of sustain (83.7) and modest damage (20.0), for 4 curses including a doubled `All Resistances Down`.
  - **Clean option (109.4, 1 near-free curse), the previous pick:** **R00437** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Faith and Strength)*; Successful guarding fills more of the Art gauge) in deep R, **R01755** Deep Grand Drizzly Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Defeating enemies fills more of the Art gauge; Improved Sleep Resistance +1 *(status resistance, scored 0)*) in deep B, and **R00211** Deep Polished Luminous Scene (HP Recovery From Successful Guarding; HP Restoration upon Thrusting Counterattack) in deep Y. Damage 15.0, sustain 74.9, utility 21.0, penalties −1.5. Its only curse, Reduced Faith and Strength, costs a little Strength on a halberd. Take this if you'd rather not carry the resistance and rot curses: it gives up only 2.8 points.
  - **Near-tie (109.9, 4 curses):** R00715 Deep Polished Drizzly Scene (HP Recovery From Successful Guarding; Improved Fire Damage Negation +1 *(curse: Reduced Flask HP Restoration)*) in place of R00306 trades `Physical Attack Up +3` and one `All Resistances Down` for fire negation.
  - **Near-tie (108.7, 2 near-free curses):** R00162 in deep R with **R01318** Deep Grand Drizzly Scene (Successful guarding fills more of the Art gauge; Improved Frenzied Flame Incantations *(out of focus)*; Improved Affinity Damage Negation +1 *(curse: Reduced Dexterity and Faith)*) in deep B and R00211 in deep Y.
  - **Damage near-tie (108.3, 3 curses):** R00437 in deep R, R00306 in deep B, and **R01201** Deep Grand Luminous Scene ([Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Improved Flail Attack Power *(off-focus, scored 0)*; Improved Physical Damage Negation +1 *(curse: Near Death Reduces Max HP)*) in deep Y. Damage 20.0.

## Alternative: Forgotten Guardian's Goblet (Normal G B B / Deep R B W)

**Score 104.7:** damage 21.5, sustain 83.7, utility 11.0, penalties −11.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(out of focus)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal B | **R01922** Witch's Brooch | [Guardian] Slowly restores nearby allies' HP while Art is active; [Guardian] Successful guards send out shockwaves while ability is active; Vigor +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep B | **R00306** Deep Polished Drizzly Scene | HP Recovery From Successful Guarding; Physical Attack Up +3 *(curse: All Resistances Down)* |
| Deep W | **R01527** Deep Grand Luminous Scene (Yellow) | [Guardian] Character Skill Boosts Damage Negation of Nearby Allies; Successful guarding fills more of the Art gauge +1 *(curse: Rot Buildup When Below Max HP)*; Increased Maximum HP *(curse: All Resistances Down)* |

- **Curses: 4**, the same as the Chalice, with `All Resistances Down` twice.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Loop:** the Chalice build with its Night Invader relic in the green slot. It loses Auto Charge +3, so the Art comes back more slowly (utility 11.0 vs 20.0).
- **Trade-offs:** 7.5 points below the Chalice, and it needs 4 Sovereign Sigils to unlock. Use it only if you don't have the Chalice. The previous 1-curse pick (R00437, R01755, R00211 deep) still scores 101.9 here. **R01182** Grand Tranquil Scene ([Guardian] Successful guards send out shockwaves while ability is active; Improved Throwing Pot Damage; Ultimate Art Auto Charge +3) in the green slot scores 103.4, trading Night Invader for Art charge.

## Assumptions and unknowns

- **Search depth:** 80 relics per slot and 2000 triples per side, split 1000 with rally and 1000 without. Not re-checked against a deeper search since the split.
- **`Reduced Damage Negation After Evading` at −8** puts it on the same level as the `Taking Damage` buildup curses. The exact size of the negation drop is unknown.
- **Multiplicative sustain** assumes heals restore a share of max HP. Whether flasks do (so the whole budget scales with max HP) is **(unverified)**. If flasks heal a fixed amount, max HP is somewhat overvalued.
- **Damage and sustain still add to each other.** Within each side, effects compound, so a loadout that piles into one side gets increasing returns. That's part of why the top loadouts lean into sustain. A damage × eHP model would favor balance more. It isn't in CLAUDE.md.
- **Sizes:** `Increased Maximum HP` is +10% per copy (data tool). That copies of it, of damage negation and of poise stack and multiply is a community annotation in the data tool **(unverified)**; if they don't, the clean 109.4 loadout is the pick again. Heal amounts per fight (about 60 blocks, 10 thrust counters, the regens) are guesses. The Vigor curse at −5% max HP is a guess.
- **Post-1.03 sizes:** `Physical Attack Up` and `Improved Guard Counters` come from eldenring.wiki.gg. The guard-counter tier labels are inferred **(unverified)**.
- **Guard counter HP boost** is still scored as a guessed 18%.
- **Rally** tiers are scored as highest-only. wiki.gg says +1 and +2 stack with each other **(unverified)**.
- **Night Invader effect:** about +20% damage per CLAUDE.md. Copies are assumed not to stack **(unverified)**.
- **Stamina is unweighted** (CLAUDE.md).
- **Excluded curses:** relics with Death or Sleep `Taking Damage` curses, or with Ultimate Art Charging Impaired, were removed.
- **Chalice unlock:** needs Guardian Remembrance 2. You own Remembrance 3 and 4 relics, so it should be unlocked.
