# Raider: The Night of Dregs (self-rot loop)

> Run 2026-11-18 with `scripts/raider_dregs.py` (weights, coverage, fight model and ailment model at the top of the script); re-run 2026-11-28 on the new relic DB, again with defensive stacking and the data-tool effect sizes, and again on 2026-11-28 with **rot curses near-free**: a self-rot proc now costs exactly the Dregs regen it triggers (0.21 bars, was a guessed 0.3), and the flat penalty on each rot curse dropped from −1 to −0.5. Extra rot curses now cost about 0.5 points each instead of about 5. The best Forgotten Goblet loadout changed (87.1 → 93.7), and the Dregs build now scores **above [charged-sustain](raider-charged-sustain.md) (90.7)**. The base weights are the same as [raider-charged-sustain.md](raider-charged-sustain.md); this file covers only what Dregs changes. Re-scored 2026-11-29 after the shared curse table (melee/ranged split): the best pick is unchanged (93.7, now just 0.2 above charged-sustain's 93.5); `Continuous HP Loss` now costs −2 next to a continuous regen, so the Raider's Goblet alternative takes R00535 (87.4 → 89.4). Rot curses stay near-free; the other buildup curses now take the shared melee value × 0.75.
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

Most of the search's loadouts run on this curse; the new best runs on its per-hit cousin `Taking Damage Causes Rot Buildup` instead (see below). It adds 2 rot every 0.24 s while you're at or below 85% HP (wiki.gg), and Raider lives there:

1. **Your rot bar is almost never empty**, so the Dregs ramp keeps climbing, and it keeps going between fights as long as you aren't topped up.
2. **When it procs, the rot lands on you, and Dregs heals you for it:** (0.15% + 15/1200) × 15 s ≈ 0.21 bars per proc. The model sets a self-rot proc's cost to the same 0.21 bars, so each proc nets zero (**a modeling choice**: what a rot proc costs the player is unknown; it was a guessed 0.3 bars).
3. Your own hits add 25 rot to enemies after you take damage, which triggers the same regen.

Model result: 875 rot buildup per fight / 300 resistance = **2.9 self-procs**. They cost 0.61 bars, Dregs heals 0.81 bars (self-procs plus 0.2 from enemy rot), and the ramp averages **+20%** damage.

**Loading up on rot curses is allowed and near-free.** The ramp is already at its top with one `Below Max HP` curse, so extra rot curses add nothing to damage; they add procs, which cancel against the regen, and cost −0.5 each in flat penalty. On the damage-leaning loadout below, 1 / 2 / 3 rot curses score 91.8 / 91.3 / 90.8 (procs cap at 7.5 a fight).

**Without the engine** (`--no-engine`), Dregs just fills a slot. Its ramp drops to ~+4.8% from enemy-applied buildup alone, and the best Forgotten Goblet loadout scores 87.7 (damage 25.6, sustain 71.6, penalties −14.5). The rot loop is worth **+6.0 points** there.

| Ailment model input | Value | Note |
|---|---|---|
| Fight length / hits taken | 150 s / 30 hits | guess (Raider eats hits on purpose) |
| Share of fight at ≤ 85% HP | 0.7 | guess |
| Raider ailment resistance | 300 | guess |
| `Rot Buildup When Below Max HP` | 2 per 0.24 s at ≤ 85% HP | wiki.gg |
| `Taking Damage Causes X` buildup per hit | poison 52; rot, blood, frost 44; madness 40 | wiki.gg |
| `Improved X Resistance` | +75 / +110 / +130 | wiki.gg |
| Proc cycle (proc + immunity) | 20 s | guess |
| HP lost per self-proc | rot 0.21 (= Dregs regen per proc); poison 0.2, blood 0.2, frost 0.25, madness 0.3 bars | rot: modeling choice (near-free); others guess (as in executor-sleep) |
| Flat penalty per rot curse | −0.5 | hand-weighted (was −1) |
| Flat penalty, other buildup curses | shared melee value × 0.75: `Taking Damage Causes Poison Buildup` −4.5, `Blood Loss` / `Frost` −6; `Poison Buildup When Below Max HP` −3 | guess: softened because they also feed the ramp |
| Dregs ramp, average | +4.8% enemy buildup only / +16% with a `Taking Damage` curse / +20% with a `Below Max HP` curse | guess (+4% per 20 s, 10 stacks max) |
| Dregs regen from enemy rot | 0.2 bars per fight | guess |
| Max HP (for the flat +15 HP/s) | 1200 | guess |
| `Taking Damage Causes Death/Sleep/Madness Buildup` | disqualified | shared melee rule (`scripts/scoring/curses.py`) |

All other inputs (coverage: Greataxe 0.4, Colossal 0.2, Great Hammer 0.15, skill 0.15; incoming mix: physical 0.6, each element 0.1; budget 3.0 bars; allies 2 × 0.5) are the same as the charged build.

## Results

Best loadout per vessel with a Red or White normal slot. All carry rally and the rot engine:

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 93.7 | 17.9 | 91.4 | 5.0 | −20.6 |
| Raider's Goblet | 89.4 | 33.1 | 75.8 | 5.0 | −24.6 |
| Raider's Chalice | 86.6 | 9.9 | 90.4 | 0.5 | −14.2 |
| Raider's Urn | 82.9 | 41.8 | 59.6 | 0.0 | −18.5 |
| Scadutree Grail | 81.6 | 11.2 | 95.8 | 0.5 | −25.9 |
| Sealed Raider's Urn | 78.2 | 49.5 | 47.9 | 0.0 | −19.2 |

The `--min-rally 2` run gives the same loadouts and scores on every vessel. Four of the six vessels' picks changed: the Raider's Goblet, Chalice, Urn and Scadutree Grail now carry **R00535** ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)*), whose curse now costs −2 instead of −4 because R00823's Continuous HP Recovery or the Dregs rot regen offsets the drain (−12 without one).

The penalties include the bars that rot procs cost each fight; the Dregs regen that pays them back is counted in sustain.

Utility, poise and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 93.7:** damage 17.9, sustain 91.4, utility 5.0, penalties −20.6. Also the top result of the `--min-rally 2` run. A sustain pick: it trades the three `Physical Attack Up` copies for the Rally +1/+2 pair and runs on the per-hit rot curse.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |
| Deep W | **R01124** Deep Grand Burning Scene (Red) | Attack power up when facing scarlet rot-afflicted enemy +1 *(curse: Reduced Damage Negation for Flask Usages; effect not scored, see Unknowns)*; Flask Also Heals Allies; Increased Maximum HP *(curse: **Taking Damage Causes Rot Buildup**, the engine)* |

- **Curses: 4.** Taking Damage Causes Rot Buildup (the engine: 4.4 self-procs a fight, +16% ramp; near-free under the current model). Repeated Evasions Lower Damage Negation: only chained dodges trigger it. Reduced Damage Negation for Flask Usages: don't flask mid-combo. Reduced Rune Acquisition: mild. No duplicates, **no Strength loss, no `Lower Attack`**.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2) and R02012 (+1), which stack (≈ 2.53 bars a fight).
- **Damage:** Night Invader +20% and the Dregs ramp at ~+16%. No `Physical Attack Up`.
- **Sustain:** the rally pair, two `Increased Maximum HP` copies (multiplying), Continuous HP Recovery, low-HP regen, improved flask, Dregs rot regen (1.12 bars), the Retaliate debuff; team: flask heals allies.
- **Leans on the near-free rot assumption.** The per-hit rot curse makes more procs than `Below Max HP`. Under the old 0.3-bar proc cost and −1 flat penalty it scores 86.3, below the damage-leaning pick.

## Damage-leaning: Forgotten Raider's Goblet with three `Physical Attack Up`

**Score 91.8:** damage 43.0, sustain 69.2, utility 5.0, penalties −25.4. The previous best pick, 1.9 points behind, with 2.4× the damage.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Deep R | **R00288** Deep Polished Burning Scene | Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Magic Damage Negation +2 *(curse: **Rot Buildup When Below Max HP**, the engine)* |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00128** Deep Polished Luminous Scene (Yellow) | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 7.** Rot Buildup When Below Max HP (the engine). **Lower Attack When Below Max HP** is the real cost: this build lives below 85% HP on purpose (scored −5, size **unverified**). Reduced Strength and Intelligence is a real cost on a Str S character. Reduced Vigor and Arcane costs ~5% max HP (scored inside eHP). Reduced Dexterity and Faith, Reduced Intelligence and Dexterity: near-free. Reduced Rune Acquisition: mild. No duplicates.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** R00128 (+2).
- **Damage:** Night Invader +20%, three `Physical Attack Up` (+4, +4, +3 ≈ +29%, multiplying), Dregs ramp ~+20%.
- **Tie (92.2, more sustain):** swap R00288 and R00128 for **R00162** Deep Polished Burning Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church.) in deep R and **R01209** Deep Grand Luminous Scene (Yellow) (Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)*) in deep W. Damage 34.1, sustain 79.9, penalties −26.9; 7 curses; rally +2.

## Other options

- **Fewer curses (85.5):** R00156 / R00823 / R00844 with **R01860** Deep Grand Burning Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP), **R01949** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(needs grease, scored 0)*) and **R01209** (above). Damage 26.2, sustain 71.6, penalties −17.2; 4 mild curses. Superseded by the best pick, which also has 4 curses and scores 8 points more.
- **Both rot curses (89.7):** R00162 / **R02075** Deep Grand Tranquil Scene ([Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted on Raider)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: **Taking Damage Causes Rot Buildup**)*) / R01209. 7.3 self-procs a fight, which now cancel against the regen; it no longer costs ~5 points to carry the second rot curse, but the ramp is already maxed, so it gains nothing either.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), damage-leaning

**Score 89.4:** damage 33.1, sustain 75.8, utility 5.0, penalties −24.6. 4.3 points behind the best pick. It changed with the shared table: R00535 replaces R00288, and R01209 replaces R00128. The previous pick (R00288 / R00467 / R00128) now scores 88.4.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00844** The Night of Dregs | Status Ailment Gauges Slowly Increase Attack Power; Attacks Inflict Rot when Damage is Taken; Rot in Vicinity Causes Continuous HP Recovery |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00535** Deep Polished Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)* |
| Deep B | **R00467** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: **Ultimate Art Charging Impaired**)* |
| Deep Y | **R01209** Deep Grand Luminous Scene | Physical Attack Up +3 *(curse: Reduced Vigor and Arcane)*; Improved Lightning Damage Negation +2 *(curse: Reduced Dexterity and Faith)*; Improved Physical Damage Negation +1 *(curse: **Rot Buildup When Below Max HP**, the engine)* |

- **Curses: 6.** Rot Buildup When Below Max HP (engine). **Continuous HP Loss** (−2): a constant drain, offset here by R00823's Continuous HP Recovery and the Dregs rot regen (the drain's size, ~2 HP/s, is player-reported). **Ultimate Art Charging Impaired** (−3: −15% Art gauge gain; Totem Stela is a bonus on this build, not the core loop; skip this pick if you lean on Totem). Reduced Flask HP Restoration (−3): real but mild with rally. Reduced Vigor and Arcane: ~5% max HP. Reduced Dexterity and Faith: near-free. No duplicates, no Str loss.
- **Dormant Powers:** none. **`unverified_effect` flags:** none.
- **Rally:** R00535 (+2) and R00467 (+1), stacking.
- **Damage:** Night Invader +20%, two `Physical Attack Up +3`, Dregs ramp ~+20%. **Sustain:** the rally pair, physical and lightning negation, the Retaliate debuff, R00823's max HP and regen, Dregs rot regen (0.81 bars).
- **Without the Art curse:** R00545 Deep Polished Drizzly Scene (Opaline Hardtear in possession at start of expedition *(scored 0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*) in deep B scores 85.8 (damage 34.1, sustain 67.3, penalties −20.6), 5 curses, rally +2 only.

## Gameplay loop

1. Take a hit (ideally in Retaliate). Once you're below 85% HP, the rot curse starts filling your bar, and the Dregs ramp gains +4% every 20 s.
2. For 12 s after each hit, your swings add rot to the enemy. Enemy rot procs and your own rot procs both start the Dregs regen.
3. Rally heals back what you just took when you hit back. Charged Retaliate cashes in the hits you absorbed.
4. **Don't top up to full HP between fights if you can help it.** Above 85%, the rot curse stops, and after 30 s with no buildup the ramp resets. Fighting at 60–85% HP also suits Fighter's Resolve.

**Trade-offs:**
- Self-rot procs are real damage. The model assumes the Dregs regen pays back each one in full. If a proc costs more, or the "self rot counts" wording is wrong, the loop costs up to ~1 bar a fight (more with the per-hit curse). Watch your HP bar the first time rot procs.
- Rot resistance (the Immunizing Horn Charm, +75, or `Improved Rot Resistance`) lowers procs but keeps the bar filling. None of my resistance relics made the cut, but the ramp only needs buildup, not procs, so in-run rot resistance is pure upside.
- The ramp resets whenever you go 30 s without buildup, so a long full-HP stretch between fights loses your stacks.

## Unknowns

- Whether the ramp counts your own bar (inferred from the Crossed Legs gesture), whether a draining bar counts as "active", and whether buildup during the post-proc immunity window counts.
- What a rot proc does to the player in Nightreign, and whether the Dregs regen fully covers it. The model assumes it does (near-free rot curses, by design); the old guess was 0.3 bars against 0.21 healed.
- `Attack power up when facing scarlet rot-afflicted enemy` (on R01124) isn't in the damage table, so it scores 0. Dregs puts rot on enemies, so it may be worth something here.
- The Dregs regen radius, and whether "rot inflicted" means a full proc or any buildup. If it means any buildup, the regen would be near-permanent and the build much stronger.
- Average ramp sizes (+4.8 / +16 / +20%) are guesses from the wiki's +4% per 20 s.
- Rally, Night Invader, and every size marked "guess" in the script.
- Vessel slot colors now come from the game's chalice table (`reference/vessels.json`); the grails' colors are still from wiki.gg.

## Sources

- https://eldenring.wiki.gg/wiki/Nightreign:The_Night_of_Dregs (all three Dregs effects and their numbers)
- https://eldenring.wiki.gg/wiki/Nightreign:Effects (Crossed Legs: 10 madness / 2 s; resistance +75/+110/+130; buildup curse rates)
- https://mobalytics.gg/elden-ring-nightreign/wiki/relics/the-night-of-dregs (blocked; effect description per search snippet)
