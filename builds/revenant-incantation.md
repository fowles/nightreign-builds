# Revenant: Incantation Caster (general)

> Run 2026-11-02 with `uv run scripts/revenant_incant.py --build general`; re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The Chalice stays on top but swaps R01950 for R00969, a second `Increased Maximum HP` plus physical negation (48.5 → 50.9). The Sealed Revenant's Urn, which stacks three max HP copies, moves to second (46.4 → 49.8) and replaces the Decrepit Goblet as the alternative. Specialized variants: [revenant-fire.md](revenant-fire.md), [revenant-lightning.md](revenant-lightning.md), [revenant-beast-claw.md](revenant-beast-claw.md), [revenant-holy.md](revenant-holy.md). Character reference: [characters/revenant.md](../characters/revenant.md).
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

**What specializing costs.** Each variant must carry its spell relic and at least 3 element or school buffs. Scores drop because those slots no longer hold sustain or FP effects. The general build gets no credit for skipping a spell relic's main benefit, though: a damaging spell from the first minute. So treat this gap as an upper bound. Beast Claw without a focus minimum (52.2) now scores above the general build: its model credits `Physical Attack Up` on both the spell and the claws, and the relics that carry it often carry max HP too.

| Build | No focus minimum | With 3+ focus buffs | Best focused vessel |
|---|---|---|---|
| General | 50.9 | n/a | Revenant's Chalice |
| Dragonfire | 45.6 | 40.4 (4 curses), 37.8 (1 curse) | Sealed Revenant's Urn, Revenant's Chalice |
| Lightning Spear | 45.1 | 42.8 | Sealed Revenant's Urn |
| O, Flame! | 43.5 | 40.4 | Decrepit Revenant's Goblet |
| Beast Claw | 52.2 | 47.6 (6 curses), 40.1 (1 curse) | Sealed Revenant's Urn, Decrepit Revenant's Goblet |
| Wrath of Gold | 44.9 | 35.1 | Revenant's Chalice |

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

Damage is scored per source, as in the Ironeye builds, because a single fire spell takes its school, fire and incantation buffs together. Utility, poise and curse penalties are still hand-weighted. Spell damage types come from base Elden Ring; the Nightreign pages I could read don't state them **(unverified)**.

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Revenant's Chalice | 50.9 | 8.9 | 33.1 | 14.8 | −6.0 |
| Sealed Revenant's Urn | 49.8 | 6.8 | 38.7 | 8.7 | −4.5 |
| Decrepit Revenant's Goblet | 48.1 | 6.8 | 37.5 | 9.2 | −5.5 |
| Revenant's Urn | 47.8 | 9.5 | 35.4 | 11.9 | −9.0 |
| Revenant's Goblet | 45.1 | 0.4 | 40.5 | 8.8 | −4.5 |
| Scadutree Grail | 43.8 | 13.6 | 25.0 | 9.7 | −4.5 |
| Forgotten Revenant's Goblet | 43.6 | 2.1 | 38.6 | 8.9 | −6.0 |
| Giant's Cradle Grail | 43.5 | 9.1 | 35.4 | 9.0 | −10.0 |
| Soot-Covered Revenant's Urn | 42.9 | 9.8 | 19.0 | 14.7 | −0.5 |
| Sacred Erdtree Grail | 39.4 | 6.4 | 18.8 | 14.2 | 0.0 |
| Spirit Shelter Grail | 34.9 | 8.6 | 17.5 | 10.2 | −1.5 |

Stacked max HP and negation moved most rows up, and pulled damage down: the search now spends `Improved Incantations` slots on a second or third `Increased Maximum HP`. The Chalice, Revenant's Urn and Giant's Cradle rows carry `Taking Damage Causes Frost Buildup` (on R00969, and on R01896 in the Urn); see the curse rules before taking them.

## Best: Revenant's Chalice (Normal B G W / Deep B Y G)

**Score 50.9:** damage 8.9, sustain 33.1, utility 14.8, penalties −6.0. Unlocks through Revenant Remembrance 2.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R00938** Grand Tranquil Scene | [Revenant] Strengthens family and allies when Ultimate Art is activated; HP Restoration upon Whip Attacks *(scored 0)*; Vigor +3 |
| Normal W | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep B | **R00969** Deep Grand Drizzly Scene | [Duchess] Use Character Skill for Brief Invulnerability *(wasted on Revenant)*; Increased Maximum HP *(curse: Rot Buildup When Below Max HP)*; Improved Physical Damage Negation +2 *(curse: Taking Damage Causes Frost Buildup)* |
| Deep Y | **R00475** Deep Polished Luminous Scene | [Revenant] Increased Max FP upon Ability Activation; Defeating enemies fills more of the Art gauge |
| Deep G | **R00454** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Poison Buildup When Below Max HP)*; Improved Incantations |

- **Curses: 3.** **Taking Damage Causes Frost Buildup** is the real cost: every hit you take builds frost. At range it's survivable, but this is the curse type CLAUDE.md warns about. Rot Buildup When Below Max HP and Poison Buildup When Below Max HP are small costs at range, but two different status bars fill whenever you're hurt.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00454 (+2).
- **Why it changed:** R00969's `Increased Maximum HP` now multiplies with R00823's, and it adds `Improved Physical Damage Negation +2`. The previous pick, with **R01950** Deep Polished Drizzly Scene (Improved Incantations +1 *(curse: Reduced Damage Negation for Flask Usages)*; Flask Also Heals Allies) in deep B, scores 46.6 (damage 11.8, sustain 25.7, utility 15.1, penalties −4.0). It has no `Taking Damage` curse and more damage. Take it if the frost buildup worries you. With **R00139** Deep Polished Drizzly Scene (Improved Incantations +1 *(curse: Reduced Strength and Intelligence)*; Improved Flask HP Restoration) there instead, it scores 46.1 with 2 near-free curses.
- **Near tie with fewer curses (50.0):** swap R00454 for **R01374** Deep Grand Tranquil Scene (Improved Incantations; Partial HP Restoration upon Post-Damage Attacks; Improved Sleep Resistance +1). Damage 8.9, sustain 30.7, utility 14.8, penalties −4.5, and 2 curses (both on R00969). Rally drops to base.

## Alternative: Sealed Revenant's Urn (Normal Y B B / Deep G G R)

**Score 49.8:** damage 6.8, sustain 38.7, utility 8.7, penalties −4.5. Second on score, the best vessel without the Chalice's remembrance unlock, and no `Taking Damage` buildup. Costs 4 Sovereign Sigils.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00817** Grand Luminous Scene | HP Restoration upon Greatsword Attacks *(scored 0)*; Flask Also Heals Allies; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Revenant)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep G | **R00371** Deep Polished Tranquil Scene | Cerulean Crystal Tear in possession at start of expedition; Increased Maximum HP *(curse: Poison Buildup When Below Max HP)* |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted on Revenant)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Curses: 3.** Poison Buildup When Below Max HP (small at range), Reduced Rune Acquisition, Near Death Reduces Max HP.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R02012 (+1).
- **A pure sustain loadout:** three `Increased Maximum HP` copies, now multiplying, plus team flask heals. It carries no `Improved Incantations`, so its damage (6.8) comes from Night Invader and family alone. Two other loadouts tie at 49.8 (R02010 or R00156 with R01926 in the normal slots), and one at 49.7 keeps an `Improved Incantations` and drops to 2 curses.
- **Decrepit Revenant's Goblet (48.1)** is third. The previous Goblet pick (R00813, R01915, R00156 / R01686, R00368, R00475) still scores 47.0 and keeps three incantation buffs (damage 13.1).

## Playing it

**Loop:** summon a family member and hang back. Cast from the best seal you find, using claws when you run out of FP or need to tag enemies for ghosts. Each raised ghost adds max FP through R00475, so clearing camps early pays off by the boss. Night Invader kills add up to about +20% damage. Fire Immortal March for revives or big burst windows.

**Trade-offs:**
- It's the safest and steadiest of the five builds, but its damage depends on what seals drop. It carries no spell relic, so until you find a better seal you only have what the Finger Seal starts with.
- Rally is the biggest unknown. If spells trigger it, its value quadruples (`--rally 1`) and the general top score jumps to 79.8, on the Revenant's Chalice (Sealed Urn 77.2). The search then drops `Improved Incantations` entirely on the Chalice and fills the rest with sustain, which turns this into a different build. Test it in game by casting at an enemy right after taking a hit.

## Sources
- https://eldenring.wiki.gg/wiki/Nightreign:Revenant
- https://eldenring.wiki.gg/wiki/Nightreign:Finger_Seal
- https://eldenring.wiki.gg/wiki/Nightreign:Relics
- https://eldenringnightreign.wiki.fextralife.com/Improved_Sorceries_or_Incantations
- https://www.millenium.org/guide/425411.html
