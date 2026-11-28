# Raider: The Night of Dregs (self-rot loop)

> Run 2026-11-18 with `scripts/raider_dregs.py` (weights, coverage, fight model and ailment model at the top of the script); re-run 2026-11-28 on the new relic DB. Changes: the best and the Raider's Goblet picks are unchanged, but R00246 is gone, so the rally +2 sustain variant now uses the new R01949 (80.4 → 80.7), and the Urn rows moved up. The base weights are the same as [raider-charged-sustain.md](raider-charged-sustain.md); this file covers only what Dregs changes.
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

The search picked this curse in every vessel's best loadout. It adds 2 rot every 0.24 s while you're at or below 85% HP (wiki.gg), and Raider lives there:

1. **Your rot bar is almost never empty**, so the Dregs ramp keeps climbing, and it keeps going between fights as long as you aren't topped up.
2. **When it procs, the rot lands on you, and Dregs heals you for it:** (0.15% + 15/1200) × 15 s ≈ 0.21 bars per proc against an assumed 0.3-bar rot tick. Net cost: ~0.09 bars per proc.
3. Your own hits add 25 rot to enemies after you take damage, which triggers the same regen.

Model result: 875 rot buildup per fight / 300 resistance = **2.9 self-procs**. That costs 0.87 bars, Dregs heals 0.81 bars (self-procs plus enemy rot), and the ramp averages **+20%** damage.

**Without the engine** (`--no-engine`), Dregs just fills a slot. Its ramp drops to ~+4.8% from enemy-applied buildup alone, and the best loadout scores 78.0 (Forgotten Goblet), the same as the [charged-sustain](raider-charged-sustain.md) build. The other vessels score Raider's Goblet 77.0, Raider's Chalice 73.2, Raider's Urn 71.7. The rot loop is worth **+4.6 points** on the Forgotten Goblet, almost all of it damage (12 → 34).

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

Best loadout per vessel with a Red or White normal slot (all carry rally and the rot engine):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 82.6 | 34.1 | 69.0 | 5.0 | −25.5 |
| Raider's Goblet | 81.6 | 43.0 | 55.2 | 5.0 | −21.7 |
| Raider's Chalice | 79.2 | 38.6 | 66.7 | 5.0 | −31.1 |
| Raider's Urn | 76.2 | 54.4 | 50.4 | 0.0 | −28.6 |
| Sealed Raider's Urn | 73.3 | 49.5 | 41.0 | 0.0 | −17.2 |
| Scadutree Grail | 72.0 | 30.2 | 62.4 | 0.0 | −20.6 |

The penalties look large because they include the 0.87 bars that rot procs cost each fight. The Dregs regen that pays most of it back is counted in sustain.

Utility, poise and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 82.6:** damage 34.1, sustain 69.0, utility 5.0, penalties −25.5.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep G | **R00531** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Strength and Intelligence)*; Physical Attack Up +4 *(curse: Reduced Dexterity and Faith)* |
| Deep W | **R01209** Deep Grand Luminous Scene (Yellow) | Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)* |

- **Curses: 5.** Rot Buildup When Below Max HP (the engine, wanted). Reduced Dexterity and Faith appears **twice** (duplicate; both stats near-free). Reduced Strength and Intelligence is a real cost on a Str S character. Reduced Vigor and Arcane costs ~5% max HP (scored inside eHP); the Arcane part is free.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00531 (+1).
- **Damage:** Night Invader +20%, Physical Attack Up +4 and +3 (multiply), and the Dregs ramp at ~+20%.
- **Sustain:** rally +1, max HP, Continuous HP Recovery, low-HP regen, Dregs rot regen, physical and lightning negation, low-HP negation, and the Retaliate debuff.

**Tie (82.6, more damage):** swap the deep side for **R00288** Deep Polished Burning Scene (Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Magic Damage Negation +2 *(curse: Rot Buildup When Below Max HP)*), **R01065** Deep Grand Tranquil Scene (Defeating enemies fills more of the Art gauge +1 *(curse: Repeated Evasions Lower Damage Negation)*; Greenspill Crystal Tear in possession at start of expedition; Physical Attack Up +4 *(curse: **Ultimate Art Charging Impaired**)*), and **R00128** in W (see the alternative below). Score split: damage 43.0, sustain 55.2, utility 8.0, penalties −23.7; 6 curses; rally +2. It was a near-tie at 82.1 before. The new scan cleared R01065's `unverified_effect` flag, which removed that penalty. It still carries `Ultimate Art Charging Impaired`, so I'd skip it. It is also the top result of the `--min-rally 2` run. Swapping R01065 for **R02003** Deep Grand Tranquil Scene (Critical hits fill more of the Art gauge +1 *(curse: Reduced Rune Acquisition)*; Spark Aromatic in possession at start of expedition; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*) drops that curse for 82.1, but it still has 6 curses.

## Sustain variant: Forgotten Raider's Goblet with rally +2

**Score 80.7:** damage 26.2, sustain **71.6**, utility 5.0, penalties −22.1. This is a one-relic swap from the best pick: R01949 replaces R00531 in the deep G slot. It's the best rally +2 loadout (`--min-rally 2`) that keeps the best pick's `Below Max HP` engine, has no `Ultimate Art Charging Impaired`, and carries 4 curses or fewer. It is 1.9 points behind the best pick on total, all of it damage.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(needs grease, scored 0)* |
| Deep W | **R01209** Deep Grand Luminous Scene (Yellow) | Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)* |

- **Curses: 4, all mild.** Rot Buildup When Below Max HP (the engine). Repeated Evasions Lower Damage Negation: only chained dodges trigger it. Reduced Dexterity and Faith: near-free. Reduced Vigor and Arcane: ~5% max HP. No duplicates, and **no Strength loss**, unlike R00531 in the best pick.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01949 (+2).
- **Sustain:** rally +2, max HP, Continuous HP Recovery, low-HP regen, Dregs rot regen, negation for physical, lightning and low HP, and the Retaliate debuff (R01860).
- **Gives up:** `Physical Attack Up +4` (damage 34 → 26). The grease buff only works if you carry and use grease, and isn't scored.
- **More sustain, different engine:** **R02075** Deep Grand Tranquil Scene ([Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Raider)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: **Taking Damage Causes Rot Buildup**)*) swaps the engine for the per-hit rot curse. Two loadouts use it:
  - R01860 / R02075 / **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.) scores 80.2: damage 24.0, sustain 74.5, penalties −23.3, only 2 curses.
  - R01860 / R02075 / **R00128** scores 81.4: damage 31.7, sustain 71.8, penalties −27.1, 3 curses.

  In both, the model has rot building on every hit instead of below 85% HP: 4.4 self-procs a fight instead of 2.9, a +16% ramp instead of +20%, and 1.32 bars of proc cost against 1.12 bars of Dregs regen. That leans harder on the least-certain part of the loop (what a self rot proc costs), so I'd stay on the `Below Max HP` engine. CLAUDE.md treats `Taking Damage` buildup curses as near-disqualifying only for guard-heavy builds, and this Raider tanks hits rather than blocking.
- **Not recommended:** stacking both rot curses (R00162 / R02075 / R01209) shows the highest sustain, 83.3, but it scores 78.5 overall with −43.0 penalties. Most of that sustain is Dregs regen paying back its own extra procs.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), damage-leaning

**Score 81.6:** damage 43.0, sustain 55.2, utility 5.0, penalties −21.7. One point behind, with 26% more damage and rally +2.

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
- **Trade-offs:** it drops the Retaliate debuff, physical negation and low-HP negation from the top pick. If you'd rather hit harder and lean on rally +2, this is the one.

## Gameplay loop

1. Take a hit (ideally in Retaliate). Once you're below 85% HP, the rot curse starts filling your bar, and the Dregs ramp gains +4% every 20 s.
2. For 12 s after each hit, your swings add rot to the enemy. Enemy rot procs and your own rot procs both start the Dregs regen.
3. Rally (+1 or +2) heals back what you just took when you hit back. Charged Retaliate cashes in the hits you absorbed.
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
- Vessel slot colors come from wiki.gg. Check them on the in-game Relic Rites screen.

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:The_Night_of_Dregs (all three Dregs effects and their numbers)
- https://eldenring.wiki.gg/wiki/Nightreign:Effects (Crossed Legs: 10 madness / 2 s; resistance +75/+110/+130; buildup curse rates)
- https://mobalytics.gg/elden-ring-nightreign/wiki/relics/the-night-of-dregs (blocked; effect description per search snippet)
