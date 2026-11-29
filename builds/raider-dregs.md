# Raider: The Night of Dregs (self-rot loop)

> Run 2026-11-18 with `scripts/raider_dregs.py` (weights, coverage, fight model and ailment model at the top of the script); re-run 2026-11-28 on the new relic DB, and again on 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply instead of counting only the highest tier) and the data-tool effect sizes. The best Forgotten Goblet loadout changed (82.6 → 87.1): a second `Increased Maximum HP` (R01257) now pays, and the deep side becomes the old damage tie plus R01257. It carries R00128's rally +2, so the default and `--min-rally 2` runs now pick the **same loadout** on every vessel but the Urn. The Raider's Goblet pick is unchanged (81.6). **The Dregs build now scores below [charged-sustain](raider-charged-sustain.md) (90.7)**, which gained more from stacking. The base weights are the same as [raider-charged-sustain.md](raider-charged-sustain.md); this file covers only what Dregs changes.
>
> **No Crossed Legs.** Night of the Demon (R00809) and Dark Night of the Demon (R00771) carry `Gesture "Crossed Legs" Builds Up Madness`, the usual way to keep the Dregs ramp going. Both are excluded from the search. Raider feeds his own status bar with a buildup curse instead, which he triggers just by being hurt.
>
> Character reference: [characters/raider.md](../characters/raider.md).

## The relic

**R00844 The Night of Dregs** (Red, standard, no curses; drops from Traitorous Straghess / the Dreglord). Values from wiki.gg:

| Effect | What it does |
|---|---|
| Status Ailment Gauges Slowly Increase Attack Power | While any status buildup is active, +4% damage every 20 s, up to 10 stacks (+40%). Resets after 30 s with no buildup. |
| Attacks Inflict Rot when Damage is Taken | For 12 s after you take damage, weapon attacks add 25 rot. |
| Rot in Vicinity Causes Continuous HP Recovery | For 15 s after rot is inflicted on you, a nearby ally, or a nearby enemy, regain (0.15% max HP + 15) HP/s. |

**Whose bar counts:** wiki.gg doesn't say. It's almost certainly **your own**: the Crossed Legs gesture (10 madness every 2 s on yourself) is only useful as a way to feed this ramp **(inferred, unverified)**.

## The engine: `Rot Buildup When Below Max HP`

The search picked this curse in every vessel's best loadout except the Scadutree Grail's. It adds 2 rot every 0.24 s while you're at or below 85% HP (wiki.gg), and Raider lives there:

1. **Your rot bar is almost never empty**, so the Dregs ramp keeps climbing, and it keeps going between fights as long as you aren't topped up.
2. **When it procs, the rot lands on you, and Dregs heals you for it:** (0.15% + 15/1200) × 15 s ≈ 0.21 bars per proc against an assumed 0.3-bar rot tick. Net cost: ~0.09 bars per proc.
3. Your own hits add 25 rot to enemies after you take damage, which triggers the same regen.

Model result: 875 rot buildup per fight / 300 resistance = **2.9 self-procs**. That costs 0.87 bars, Dregs heals 0.81 bars (self-procs plus enemy rot), and the ramp averages **+20%** damage.

**Without the engine** (`--no-engine`), Dregs just fills a slot. Its ramp drops to ~+4.8% from enemy-applied buildup alone, and the best loadout scores 84.5 (Forgotten Goblet), 6 points below the [charged-sustain](raider-charged-sustain.md) build's 90.7 on the same vessel. The other vessels score Raider's Chalice 77.3, Raider's Goblet 77.1, Scadutree Grail 75.7, Raider's Urn 71.7. The rot loop is worth **+2.6 points** on the Forgotten Goblet: damage doubles (22 → 43), but the proc cost eats most of it.

| Ailment model input | Value | Note |
|---|---|---|
| Fight length / hits taken | 150 s / 30 hits | guess (Raider eats hits on purpose) |
| Share of fight at ≤ 85% HP | 0.7 | guess |
| Raider ailment resistance | 300 | guess |
| `Rot Buildup When Below Max HP` | 2 per 0.24 s at ≤ 85% HP | wiki.gg |
| `Taking Damage Causes X` buildup per hit | poison 52; rot, blood, frost 44; madness 40 | wiki.gg |
| `Improved X Resistance` | +75 / +110 / +130 | wiki.gg |
| Proc cycle (proc + immunity) | 20 s | guess |
| HP lost per self-proc | poison 0.2, rot 0.3, blood 0.2, frost 0.25, madness 0.3 bars | guess (as in executor-sleep) |
| Dregs ramp, average | +4.8% enemy buildup only / +16% with a `Taking Damage` curse / +20% with a `Below Max HP` curse | guess (+4% per 20 s, 10 stacks max) |
| Dregs regen from enemy rot | 0.2 bars per fight | guess |
| Max HP (for the flat +15 HP/s) | 1200 | guess |
| `Taking Damage Causes Death/Sleep Buildup` | disqualified | CLAUDE.md |

All other inputs (coverage: Greataxe 0.4, Colossal 0.2, Great Hammer 0.15, skill 0.15; incoming mix: physical 0.6, each element 0.1; budget 3.0 bars; allies 2 × 0.5) are the same as the charged build.

## Results

Best loadout per vessel with a Red or White normal slot. All carry rally; all but the Scadutree Grail carry the rot engine:

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 87.1 | 43.0 | 69.2 | 5.0 | −30.2 |
| Raider's Goblet | 81.6 | 43.0 | 55.2 | 5.0 | −21.7 |
| Raider's Chalice | 79.5 | 38.6 | 66.3 | 5.5 | −30.8 |
| Raider's Urn | 76.2 | 54.4 | 50.4 | 0.0 | −28.6 |
| Scadutree Grail | 75.7 | 6.2 | 73.5 | 0.5 | −4.5 |
| Sealed Raider's Urn | 73.3 | 49.5 | 41.0 | 0.0 | −17.2 |

The `--min-rally 2` run gives the same loadouts and scores on every vessel except the Raider's Urn (73.5: damage 41.8, sustain 62.5, penalties −30.7).

The penalties look large because they include the 0.87 bars that rot procs cost each fight. The Dregs regen that pays most of it back is counted in sustain. The Scadutree Grail's best skips the engine entirely: two `Increased Maximum HP` copies (R00813, R00851, now multiplying), `Vigor +3`, two low-HP negation effects and rally +2 outscore the rot loop on an all-red vessel.

Utility, poise and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 87.1:** damage 43.0, sustain 69.2, utility 5.0, penalties −30.2. Also the top result of the `--min-rally 2` run.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R00288** Deep Polished Burning Scene | Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Magic Damage Negation +2 *(curse: **Rot Buildup When Below Max HP**, the engine)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00128** Deep Polished Luminous Scene (Yellow) | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 7.** Rot Buildup When Below Max HP (the engine, wanted). **Lower Attack When Below Max HP** is the real cost: this build lives below 85% HP on purpose, so it's on most of the fight (−8.5% attack per the executor-sleep config, **unverified**; scored −5 here). Reduced Strength and Intelligence is a real cost on a Str S character. Reduced Vigor and Arcane costs ~5% max HP (scored inside eHP); the Arcane part is free. Reduced Dexterity and Faith, Reduced Intelligence and Dexterity: near-free. Reduced Rune Acquisition: mild. No duplicates.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00128 (+2).
- **Damage:** Night Invader +20%, three `Physical Attack Up` (+4, +4, +3 ≈ +29%, multiplying), and the Dregs ramp at ~+20%.
- **Sustain:** rally +2, two `Increased Maximum HP` copies (now multiplying), Continuous HP Recovery, low-HP regen, Dregs rot regen, magic and affinity negation.
- **Gives up from the previous pick** (R01860 / R00531 / R01209, which still scores 82.6): the Retaliate debuff, physical, lightning and low-HP negation, and the duplicate Reduced Dexterity and Faith.
- **Tie (87.0, more sustain):** swap R00288 and R00128 for **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.) in deep R and **R01209** Deep Grand Luminous Scene (Yellow) (Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)*) in deep W. Damage 34.1, sustain 79.9, penalties −32.1; 7 curses; rally +2. Physical and lightning negation now stack with R01257's affinity negation.
- **Without `Lower Attack`:** all of the search's top 6 on this vessel (down to 84.7) use R01257. Without it, the previous damage tie, R00288 / **R02003** Deep Grand Tranquil Scene (Critical hits fill more of the Art gauge +1 *(curse: Reduced Rune Acquisition)*; Spark Aromatic in possession at start of expedition; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*) / R00128, hand-scores 82.1 with 6 curses. (R01065 in place of R02003 scores 82.6 but carries `Ultimate Art Charging Impaired`.)

## Fewer curses: Forgotten Raider's Goblet with R01949

**Score 80.7:** damage 26.2, sustain 71.6, utility 5.0, penalties −22.1. Unchanged by the new rules. Before this re-run it was the rally +2 sustain variant; now both runs pick the best loadout above, which already has rally +2. It stays here as the 4-curse option: 6.4 points behind the best pick, mostly damage, for 3 fewer curses and no `Lower Attack` or Strength loss.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(needs grease, scored 0)* |
| Deep W | **R01209** Deep Grand Luminous Scene (Yellow) | Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)* |

- **Curses: 4, all mild.** Rot Buildup When Below Max HP (the engine). Repeated Evasions Lower Damage Negation: only chained dodges trigger it. Reduced Dexterity and Faith: near-free. Reduced Vigor and Arcane: ~5% max HP. No duplicates, and **no Strength loss**.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01949 (+2).
- **Sustain:** rally +2, max HP, Continuous HP Recovery, low-HP regen, Dregs rot regen, negation for physical, lightning and low HP, and the Retaliate debuff (R01860).
- **Gives up:** damage 43 → 26 (one `Physical Attack Up` instead of three). The grease buff only works if you carry and use grease, and isn't scored.
- **More sustain, different engine:** **R02075** Deep Grand Tranquil Scene ([Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Raider)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: **Taking Damage Causes Rot Buildup**)*) swaps the engine for the per-hit rot curse. Two loadouts use it (both unchanged):
  - R01860 / R02075 / **R00162** (see above) scores 80.2: damage 24.0, sustain 74.5, penalties −23.3, only 2 curses.
  - R01860 / R02075 / **R00128** scores 81.4: damage 31.7, sustain 71.8, penalties −27.1, 3 curses.

  In both, the model has rot building on every hit instead of below 85% HP: 4.4 self-procs a fight instead of 2.9, a +16% ramp instead of +20%, and 1.32 bars of proc cost against 1.12 bars of Dregs regen. That leans harder on the least-certain part of the loop (what a self rot proc costs), so I'd stay on the `Below Max HP` engine. CLAUDE.md treats `Taking Damage` buildup curses as near-disqualifying only for guard-heavy builds, and this Raider tanks hits rather than blocking.
- **Not recommended:** stacking both rot curses (R00162 / R02075 / R01209) shows the highest sustain, 83.3, but it scores 78.5 overall with −43.0 penalties. Most of that sustain is Dregs regen paying back its own extra procs.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), damage-leaning

**Score 81.6:** damage 43.0, sustain 55.2, utility 5.0, penalties −21.7. Unchanged. 5.5 points behind the best pick, with the same damage and two curses fewer (5). It's the best pick's loadout with R00545 in place of R01257.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00288** Deep Polished Burning Scene | Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Magic Damage Negation +2 *(curse: **Rot Buildup When Below Max HP**, the engine)* |
| Deep B | **R00545** Deep Polished Drizzly Scene | Opaline Hardtear in possession at start of expedition *(scored 0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 5.** Rot Buildup When Below Max HP (engine). Reduced Dexterity and Faith, Reduced Intelligence and Dexterity: near-free. Reduced Vigor and Arcane: ~5% max HP. Reduced Damage Negation for Flask Usages: don't flask mid-combo. No duplicates, and no Str loss.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00128 (+2).
- **Damage:** three `Physical Attack Up` (+4, +4, +3 ≈ +29%), Night Invader +20%, and the Dregs ramp at ~+20%.
- **Trade-offs:** against the top pick it loses the second `Increased Maximum HP` and affinity negation, and takes the flask-negation curse. In return it drops `Lower Attack When Below Max HP` and the Strength loss. If those two curses bother you more than ~14 sustain points, this is the one.

## Gameplay loop

1. Take a hit (ideally in Retaliate). Once you're below 85% HP, the rot curse starts filling your bar, and the Dregs ramp gains +4% every 20 s.
2. For 12 s after each hit, your swings add rot to the enemy. Enemy rot procs and your own rot procs both start the Dregs regen.
3. Rally (+2) heals back what you just took when you hit back. Charged Retaliate cashes in the hits you absorbed.
4. **Don't top up to full HP between fights if you can help it.** Above 85%, the rot curse stops, and after 30 s with no buildup the ramp resets. Fighting at 60–85% HP also suits Fighter's Resolve.

**Trade-offs:**
- Self-rot procs are real damage. If the Dregs regen numbers or the "self rot counts" wording turn out wrong, the loop costs ~0.9 bars a fight for nothing. Watch your HP bar the first time rot procs.
- Rot resistance (the Immunizing Horn Charm, +75, or `Improved Rot Resistance`) lowers procs but keeps the bar filling. None of my resistance relics made the cut, but the ramp only needs buildup, not procs, so in-run rot resistance is pure upside.
- The ramp resets whenever you go 30 s without buildup, so a long full-HP stretch between fights loses your stacks.

## Unknowns

- Whether the ramp counts your own bar (inferred from the Crossed Legs gesture), whether a draining bar counts as "active", and whether buildup during the post-proc immunity window counts.
- What a rot proc does to the player in Nightreign (0.3 bars is a guess), and whether the Dregs regen fully covers it.
- The Dregs regen radius, and whether "rot inflicted" means a full proc or any buildup. If it means any buildup, the regen would be near-permanent and the build much stronger.
- Average ramp sizes (+4.8 / +16 / +20%) are guesses from the wiki's +4% per 20 s.
- Rally, Night Invader, and every size marked "guess" in the script.
- Vessel slot colors now come from the game's chalice table (`reference/vessels.json`); the grails' colors are still from wiki.gg.

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:The_Night_of_Dregs (all three Dregs effects and their numbers)
- https://eldenring.wiki.gg/wiki/Nightreign:Effects (Crossed Legs: 10 madness / 2 s; resistance +75/+110/+130; buildup curse rates)
- https://mobalytics.gg/elden-ring-nightreign/wiki/relics/the-night-of-dregs (blocked; effect description per search snippet)
