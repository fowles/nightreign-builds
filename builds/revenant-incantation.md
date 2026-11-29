# Revenant: Incantation Caster (general)

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build general`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Chalice stays on top but swaps R01950 for R00969, a second `Increased Maximum HP` plus physical negation (48.5 → 50.9). The Sealed Revenant's Urn, which stacks three max HP copies, moves to second (46.4 → 49.8) and replaces the Decrepit Goblet as the alternative. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): cheaper on-hit and below-max-HP curses at range let the Chalice take R02189, R01257 and R00813, a pure sustain loadout with 8 curses and no incantation buff (50.9 → 58.6); the Sealed Urn stays the alternative with new deep relics (49.8 → 54.0). Re-run 2026-11-29 with the joint six-slot local search: the Chalice is unchanged, the Sealed Urn swaps R00817 for an equal-scoring R02010, and three lower rows improved. Specialized variants: [revenant-fire.md](revenant-fire.md), [revenant-lightning.md](revenant-lightning.md), [revenant-beast-claw.md](revenant-beast-claw.md), [revenant-holy.md](revenant-holy.md). Character reference: [characters/revenant.md](../characters/revenant.md).
>
> **Meta check:** I found no current Deep of Night guide for a Revenant caster and no guide using the incantation-changing relics. General guides agree on HP, FP, damage negation and whichever incantation type you run. Every size marked as a guess below comes from me, not a source.

**Goal:** stay at range and cast Faith incantations from whatever seals the run drops, with a family member out. Save Immortal March for revives and boss burst.

## Can your relics support a focus?

**Yes, all four, including holy.** The limit is the spell relic and its colors, not the number of buffs.

| Focus | Spell relics owned | Element buff relics | School buff relics | Verdict |
|---|---|---|---|---|
| Fire | O, Flame! ×6, Dragonfire ×2 | Fire Attack Power Up ×69 | Giants' Flame ×13, Dragon Communion ×7, Godslayer ×14, Frenzied Flame ×16 | Deepest. Two spell options |
| Lightning | Lightning Spear ×3 (blue, green only) | Lightning Attack Power Up ×64 | Dragon Cult ×7 | Enough, but fewest vessels fit |
| Beast Claw | Beast Claw ×6 | Physical Attack Up ×127 | Bestial ×11 | Enough. The new scan no longer flags the Beast Claw effect |
| Holy | Wrath of Gold ×3 | Holy Attack Power Up ×74 | Fundamentalist ×15 | Workable but weakest: the school buff doesn't cover Wrath of Gold |

Generic `Improved Incantations` adds 52 relics, all deep. It boosts every spell.

**What specializing costs.** Each variant must carry its spell relic and at least 3 element or school buffs. Scores drop because those slots no longer hold sustain or FP effects. The general build gets no credit for skipping a spell relic's main benefit, though: a damaging spell from the first minute. So treat this gap as an upper bound. Without a focus minimum every variant now drifts toward the same sustain loadout as the general build (stacked max HP, negation and rally on the Chalice), so the no-minimum column mostly measures the spell relic's cost, not a damage plan. Beast Claw comes closest to the general build (57.4): its model credits `Physical Attack Up` on both the spell and the claws, and the relics that carry it often carry max HP too.

| Build | No focus minimum | With 3+ focus buffs | Best focused vessel |
|---|---|---|---|
| General | 58.6 | n/a | Revenant's Chalice |
| Dragonfire | 49.7 | 42.4 (4 curses), 37.8 (1 curse) | Sealed Revenant's Urn, Revenant's Chalice |
| Lightning Spear | 50.7 | 45.6 | Revenant's Chalice |
| O, Flame! | 47.2 | 44.0 | Decrepit Revenant's Goblet |
| Beast Claw | 57.4 | 52.2 (7 curses), 42.4 (1 curse) | Sealed Revenant's Urn (both) |
| Wrath of Gold | 51.2 | 39.9 | Soot-Covered Revenant's Urn |

## Model

| Input | Value | Note |
|---|---|---|
| Damage share: incantations / claws / family | 0.70 / 0.10 / 0.20 | Guess. Player attack buffs are assumed not to reach family **(unverified)** |
| Spell mix: holy, no school / Fundamentalist | 0.25 / 0.15 | Guess, includes Rejection |
| Spell mix: Giants' Flame / Dragon Communion / Godslayer / Frenzied Flame | 0.12 / 0.12 / 0.08 / 0.05 | Guess |
| Spell mix: Dragon Cult / Bestial | 0.15 / 0.08 | Guess |
| `Improved Incantations` base, +1, +2 | +6 / +8 / +10% | Base from one French guide (Millenium, seen only in a search summary), +1 and +2 guessed |
| School effects (`Improved Bestial Incantations`, etc.) | +12% | wiki.gg, Fextralife |
| Fire, Holy, Lightning `Attack Power Up` | +4.5 / 5.5 / 6.5 / 10.5 / 12% | Same table as the Ironeye builds. Base to +2 confirmed on wiki.gg |
| FP binding | +1% FP = +0.4% incantation damage | Guess. Reported under utility |
| Rally | 25% of the melee anchor | Guess: claw hits only. Whether spells trigger it is **unverified** |
| `[Revenant] Strengthens family and allies` | Family +25% × 0.25 uptime, plus 3 utility points for allies | Hand-weighted |
| `[Revenant] Power up while fighting alongside family` | +10% × 0.8 uptime | Assumes Frederick |
| Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess |
| Fight HP budget / ally factor | 3.0 bars / 0.5 per ally, 2 allies | Guess |

Damage is scored per source, as in the Ironeye builds, because a single fire spell takes its school, fire and incantation buffs together. Utility and poise are still hand-weighted. Curses use the shared table in `scripts/scoring/curses.py` with Revenant scored as **ranged**: every `Taking Damage Causes X Buildup` −1.5 (Death, Sleep and Madness included), `... Buildup When Below Max HP` and `Lower Attack When Below Max HP` −1, `Ultimate Art Charging Impaired` −3 (no longer disqualifying), `Reduced Damage Negation After Evading` disqualifying, All Resistances Down −3 / −9 / −21 and Reduced Rune Acquisition −1 / −6 / −15 for 1 / 2 / 3 copies. The config keeps only stat curses (Faith ones −6, unused stats −0.5), Near Death (−2) and Repeated Evasions (−1). The old ARD-amplify term (−1 per `Taking Damage` × All Resistances Down pair) is gone. Spell damage types come from base Elden Ring; the Nightreign pages I could read don't state them **(unverified)**.

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Revenant's Chalice | 58.6 | 1.2 | 62.9 | 3.5 | −9.0 |
| Sealed Revenant's Urn | 54.0 | 9.8 | 36.8 | 12.9 | −5.5 |
| Revenant's Urn | 53.0 | 6.9 | 52.0 | 2.6 | −8.5 |
| Forgotten Revenant's Goblet | 52.1 | 0.7 | 53.9 | 6.5 | −9.0 |
| Decrepit Revenant's Goblet | 51.0 | 8.2 | 40.5 | 9.3 | −7.0 |
| Revenant's Goblet | 48.3 | 1.2 | 43.9 | 8.8 | −5.5 |
| Giant's Cradle Grail | 47.6 | 10.6 | 41.6 | 3.0 | −7.5 |
| Soot-Covered Revenant's Urn | 45.8 | 6.8 | 35.1 | 10.4 | −6.5 |
| Scadutree Grail | 44.9 | 11.3 | 30.0 | 9.6 | −6.0 |
| Sacred Erdtree Grail | 41.0 | 14.2 | 17.2 | 13.7 | −4.0 |
| Spirit Shelter Grail | 38.1 | 9.5 | 26.0 | 6.0 | −3.5 |

Every row moved up, because at range the shared table charges far less for on-hit and below-max-HP curses than the old Revenant table did (Madness −4 → −1.5, Frost and Poison −3 → −1.5, Lower Attack When Below Max HP −4 → −1). The search now takes the heavily cursed sustain relics R02189 and R01257 almost everywhere, and damage falls further: seven of the eleven rows carry no `Improved Incantations` at all. `Taking Damage Causes Frost Buildup` appears in the Chalice, Revenant's Urn, Forgotten Goblet, Giant's Cradle and Soot-Covered rows, and `Taking Damage Causes Madness Buildup` (R02189) in the Chalice, Revenant's Urn, Forgotten Goblet, Decrepit Goblet, Soot-Covered and Sacred Erdtree rows. The joint six-slot search (greedy seeds, then the best single and two-slot swaps across both sides, scored exactly; not proven optimal) found better loadouts on the Revenant's Urn (52.5 → 53.0), Giant's Cradle (47.3 → 47.6) and Sacred Erdtree (40.2 → 41.0), and equal-scoring ones on the Sealed Urn and Spirit Shelter.

## Best: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 58.6:** damage 1.2, sustain 62.9, utility 3.5, penalties −9.0. Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R00938** Grand Tranquil Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; HP Restoration upon Whip Attacks *(scored 0)*; Vigor +3 |
| Normal W | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep B | **R00969** Deep Grand Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Revenant)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)* |
| Deep Y | **R02189** Deep Grand Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Taking Damage Causes Madness Buildup)*; Improved Guard Counters +1 *(curse: Reduced Strength and Intelligence)*; Improved Physical Damage Negation +2 *(curse: Lower Attack When Below Max HP)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |

- **Curses: 8**, two of them doubled: Rot Buildup When Below Max HP and **Taking Damage Causes Frost Buildup** (R00969); **Taking Damage Causes Madness Buildup**, Reduced Strength and Intelligence and Lower Attack When Below Max HP (R02189); Lower Attack When Below Max HP again, Reduced Rune Acquisition and Reduced Strength and Intelligence again (R01257). The stat curses are near-free (neither stat is used). The two `Taking Damage` buildups are the real cost, each −1.5 at range under the shared table. Madness also drains FP, which a caster feels more than the score does. Lower Attack When Below Max HP was −4 here before, because `Expend own HP` keeps you below max; the shared ranged value is −1.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R02189 (+1).
- **Why it changed:** the old Revenant table charged −4 for Madness and −4 for Lower Attack When Below Max HP, which kept R02189 and R01257 out. At the shared ranged values they come in for their negation, max HP and rally, and R00813 takes the white slot for a fourth `Increased Maximum HP`. The result is a pure sustain loadout: four max HP copies, three negation effects, team flask heals, and no `Improved Incantations` or Night Invader effect, so damage is only 1.2. Treat it as the score's answer, not a caster build; the two lines below keep damage.
- **Keep Night Invader (57.7):** R00156 Polished Luminous Scene (Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3) in place of R00813. Damage 7.8, sustain 49.9, utility 9.0, penalties −9.0, same 8 curses.
- **Fewer curses (53.4, 3 curses):** the previous pick, capped at 3 curses (`--max-curses 3`): R00823, R00938, R00156 / R00969, **R00475** Deep Polished Luminous Scene ([Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge), **R00454** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)*; Improved Incantations). Damage 8.9, sustain 33.1, utility 14.8, penalties −3.5; curses Rot Buildup When Below Max HP, Taking Damage Causes Frost Buildup, Poison Buildup When Below Max HP; rally R00454 (+2). With **R01374** Deep Grand Tranquil Scene (Improved Incantations; Partial HP Restoration upon Post-Damage Attacks; Improved Sleep Resistance +1) in place of R00454 it scores 52.0 with 2 curses (both on R00969), rally at base. With **R01950** Deep Polished Drizzly Scene (Improved Incantations +1 *(curse: Reduced Damage Negation for Flask Usages)*; Flask Also Heals Allies) in place of R00969 it scores 49.0 with no `Taking Damage` curse.

## Alternative: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 54.0:** damage 9.8, sustain 36.8, utility 12.9, penalties −5.5. Second on score, the best vessel without the Chalice's remembrance unlock, and no `Taking Damage` buildup. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R02010** Grand Luminous Scene | Critical hits fill more of the Art gauge; Defeating enemies fills more of the Art gauge; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Revenant)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep G | **R00454** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)*; Improved Incantations |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Curses: 5.** Poison Buildup When Below Max HP (R00454), Lower Attack When Below Max HP, Reduced Rune Acquisition and Reduced Strength and Intelligence (R01257), Near Death Reduces Max HP (R00851). All small at range; none is a `Taking Damage` buildup.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00454 (+2).
- **Why it changed:** R01257 (−4 for Lower Attack When Below Max HP before, −1 now) replaces R00371, and R00454 brings rally +2 and one `Improved Incantations` in place of R02012. Three `Increased Maximum HP` copies stay, and damage rises to 9.8 (Night Invader, `Improved Incantations`, two `Physical Attack Up`). The previous normal Y relic, **R00817** Grand Luminous Scene (HP Restoration upon Greatsword Attacks *(scored 0)*; Flask Also Heals Allies; Ultimate Art Auto Charge +3), scores exactly the same (54.0: sustain 40.8, utility 8.9), trading R02010's Art gauge gains for team flask heals; the build file now holds R02010. Within 0.1 is R00156 with **R01926** Old Portrait ([Revenant] Expend own HP to fully heal nearby allies when activating Art; [Revenant] Trigger ghostflame explosion during Ultimate Art activation; Defeating enemies fills more of the Art gauge) in the normal Y and B slots.
- **Revenant's Urn (53.0)** is third, but it carries four `Taking Damage` buildups among 7 curses (Frost on R00969 and R01056, Sleep on R01056, Madness on R02189).

## Playing it

**Loop:** summon a family member and hang back. Cast from the best seal you find, using claws when you run out of FP or need to tag enemies for ghosts. The best loadout carries no damage buff, so it plays as a near-unkillable support: four max HP copies, physical and affinity negation, team flask heals and low-HP team regen. The 57.7 line adds Night Invader kills (about +20% damage); the 3-curse line adds R00475, where each raised ghost adds max FP, so clearing camps early pays off by the boss. Fire Immortal March for revives or big burst windows.

**Trade-offs:**
- It's the safest and steadiest of the five builds, but its damage depends on what seals drop. It carries no spell relic, so until you find a better seal you only have what the Finger Seal starts with.
- Eight curses, two of them `Taking Damage` buildups, is a lot to carry. The score rates them cheap because a backline caster takes few hits; if you get caught often, take the 3-curse line.
- Rally is the biggest unknown. If spells trigger it, its value quadruples (`--rally 1`) and the general top score jumps to 93.7, on the Revenant's Chalice with the same six relics as above (Sealed Urn 87.3, Revenant's Urn 87.2, Decrepit Goblet 84.9). Test it in game by casting at an enemy right after taking a hit.

## Sources
- https://eldenring.wiki.gg/wiki/Nightreign:Revenant
- https://eldenring.wiki.gg/wiki/Nightreign:Finger_Seal
- https://eldenring.wiki.gg/wiki/Nightreign:Relics
- https://eldenringnightreign.wiki.fextralife.com/Improved_Sorceries_or_Incantations
- https://www.millenium.org/guide/425411.html
