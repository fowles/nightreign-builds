# Undertaker: Successive Attacks / Survivability

> Run 2026-11-19 with `scripts/undertaker_successive.py --weapon hammer|dual`; re-run 2026-11-28 on the new relic DB, then re-run again 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now multiply), the data tool's effect sizes and the game's own vessel colors (`reference/vessels.json`). The Sealed Urn's normal row is **G G B** in the game's chalice table, so the old wiki.gg/Fextralife split is gone, and its best loadout changed: R01101 carries Night Invader in the second Green slot, and R00851's `Increased Maximum HP` (now stacking with R00823's) replaces R00224's `Physical Attack Up +4`. It scores 80.4 (was 76.5). The Chalice, Urn and Spirit Shelter loadouts are unchanged. `Attack power increased for each Night Invader defeated` is ×1.07 per kill, up to 4 stacks (`reference/stacking-data.md`); the config still scores the +20% anchor. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights, curse, Dormant Power and vessel tables at the top of the script. Every vessel with a normal Green or White slot was searched with **Glass Necklace (R01931) locked in**. The other two normal slots use the top 60 relics per slot, and the deep side keeps the best 1500 triples. Every loadout must carry rally. Re-scored 2026-11-29 after the shared curse table (melee/ranged split) and the stacking rally +1/+2 pair: the Sealed Urn pick is unchanged at 80.4; `Ultimate Art Charging Impaired` (−10 → −3) and the rally pair changed the Chalice (79.2; 81.2 dual, now the top dual total), Urn (75.2) and Spirit Shelter (70.6) loadouts.
>
> **Build as I read it:** Undertaker lives inside Trance (30% negation, hyperarmor) and keeps light-attack chains going. That keeps up Glass Necklace's `Successive Attacks Boost Attack Power`, the only copy you own. Trance tanks hits, and rally heals them back on the next chain. Loathsome Hex closes gaps and triggers the Art attack buff. The deep `Executing Art readies Character Skill` puts her straight back into Trance after Hex.
>
> Rules from CLAUDE.md: attack buffs stack and multiply; self-sustain is one eHP product; 0.4 points per 1% of damage or eHP; stamina is worth 0; rally is non-negotiable.
>
> | Model input | Value | Note |
> |---|---|---|
> | Coverage: all / weapon class | 1.0 / 0.7 | Everything is physical. Hammer share is a guess (starting hammer + Marika's Hammer drops) |
> | Coverage: initial light hit / weapon skill / crit | 0.12 / 0.05 / 0.04 | Guess. Initial = ~1/5 of chain damage × ~0.6 of damage from light chains |
> | `Successive Attacks Boost Attack Power` | 6% | +5 → +6.5 → +9% ramp (wiki.gg), **nerfed in 1.03.2. Post-nerf numbers unpublished (unverified)** |
> | `[Undertaker]` chain-finisher buff | +12% × 0.8 uptime = 9.6% | Uptime guessed. Duplicate copies assumed not to stack **(unverified)** |
> | `[Undertaker]` Art attack buff | +14% × 0.5 uptime = 7% | Hex every ~80 s (guess). Duplicates assumed not to stack **(unverified)** |
> | `[Undertaker] Executing Art readies Character Skill` | 4% negation, all damage | One extra Trance per Hex ≈ +0.1 uptime × 30%. Its ~1% damage piece is folded in |
> | `Improved Hammer Attack Power` | 10% of the hammer share | Size guessed |
> | `Taking attacks improves attack power` | 4% | Guess: Trance tanks on purpose |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess |
> | Fight HP budget | 3.0 max-HP bars | Guess |
> | Ally factor | 0.5 per ally, 2 allies | Guess |
> | Character Skill Cooldown Reduction +1/+2/+3 | 3 / 4.5 / 6 points | Hand-weighted, higher than usual: Trance uptime is this build's defense |
>
> Character reference: [characters/undertaker.md](../characters/undertaker.md).

## Results

Best loadout per vessel with the Glass Necklace locked in (single hammer). All carry rally.

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Sealed Undertaker's Urn (G G B / Y R R) | **80.4** | 19.7 | 59.2 | 5.0 | −3.5 |
| Undertaker's Chalice | 79.2 | 43.7 | 36.3 | 13.0 | −13.8 |
| Undertaker's Urn | 75.2 | 17.3 | 59.9 | 4.0 | −6.0 |
| Spirit Shelter Grail | 70.6 | 17.3 | 44.8 | 10.0 | −1.5 |

The other vessels have no normal Green or White slot, so the Necklace can't go in. **What the Necklace lock costs:** without it, the Sealed Urn scores 80.9 (sustain 66.9), with **R00891** Grand Tranquil Scene ([Undertaker] Activating Ultimate Art increases attack power; Improved Damage Negation at Low HP; Vigor +3) in the Necklace's slot. The top total without the lock is now the Soot-Covered Undertaker's Urn at 81.0, but that's a pure tank loadout (damage 2.4, sustain 87.6, 4 curses) with nothing for the chain-attack plan. The lock costs 0.5–0.6 points, so it's close to free.

Utility (Art gauge, cooldowns), poise and flat curse penalties are still hand-weighted.

## Best: Sealed Undertaker's Urn (Normal G G B / Deep Y R R)

**Score 80.4:** damage 19.7, sustain 59.2, utility 5.0, penalties −3.5. Its sustain is within 0.7 of the best Necklace loadout (the starter Urn's 59.9), with only 2 curses.

**Why it changed:** the game's chalice table gives the Sealed Urn one Blue normal slot, not two, so R01299 (Blue Night Invader) and R00823 (Blue) no longer fit together. R01101 brings Night Invader in Green instead (Strength +2 in place of Vigor +2). With max HP copies now stacking, R00851's `Increased Maximum HP` multiplies with R00823's and beats R00224's `Physical Attack Up +4` (the old loadout, re-seated in G G B, scores 75.5).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00851** Deep Grand Burning Scene | [Revenant] Increased Max FP upon Ability Activation *(wasted on Undertaker)*; Increased Maximum HP *(curse: Near Death Reduces Max HP)*; Physical Attack Up +2 |

- **Damage:** Night Invader (+20%) × Art buff (~+7%) × Successive Attacks (~+6%) × Physical Attack Up +2 (+6%), plus Strength +2 ≈ +49%.
- **Sustain:** rally +2 (≈2 bars healed per fight), two `Increased Maximum HP` copies (R00823 and R00851, which now stack) plus Great Church max HP, continuous regen, low-HP team regen, an extra Trance after every Hex, and Flask Also Heals Allies.
- **Curses: 2.** Repeated Evasions Lower Damage Negation is mild: Trance replaces the roll with a dash, and she tanks more than she dodges. **Near Death Reduces Max HP** is a real cost on a build that lets Trance soak hits and rallies back from low HP (scored −3): don't sit at low HP waiting for the next chain.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2).
- **Unlock:** 4 Sovereign Sigils.
- **Near-ties:**
  - 79.5: swap R01101 for **R00871** Grand Tranquil Scene (Changes compatible armament's skill to Flaming Strike at start of expedition *(0)*; Vigor +3; Character Skill Cooldown Reduction +3). Drops Night Invader for Vigor and Trance cooldown: damage 8.1, sustain 63.9, utility 11.0.
  - 77.7: swap R01151 for **R00191** Deep Polished Luminous Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted)*; Increased Maximum HP *(curse: All Resistances Down)*). A third max HP copy, but you lose Hex → Trance and the team flask, and it adds `All Resistances Down` (3 curses).
  - 77.3: swap R01101 for **R01557** Grand Tranquil Scene (Defeating enemies restores HP for allies but not for self; Strength +3; Character Skill Cooldown Reduction +2).
  - **1 curse (75.0):** swap R00851 for **R00857** Deep Grand Burning Scene (Improved Flask HP Restoration; Improved Death Blight Resistance +1 *(0)*; Poise +3). Damage 16.4, sustain 54.1. Take it if `Near Death Reduces Max HP` bothers you in play.

**Loop:** open with Hex to close the gap. That starts the +14% Art buff, and the deep relic hands you Trance at once. Inside Trance, chain light attacks without stopping: each hit ramps Successive Attacks, and hyperarmor and 30% negation carry you through the boss's string. Every hit you took gets paid back by rally +2 on the next chain. When Trance ends, back off and let the regen effects tick until it's back up (14 s). Auto Charge +3 keeps Hex coming, and Night Invader kills bank +20% for the rest of the run.

**Trade-offs:** no `[Undertaker]` chain-finisher tag. In this vessel it loses to Night Invader or to R00823's sustain (the Chalice carries it, below):

| Swap tested (Sealed Urn) | Score | Sustain |
|---|---|---|
| **R00804** Grand Tranquil Scene ([Undertaker] Attack power increased by landing the final blow of a chain attack; Strength +2; Faith +2) for R01101 (Night Invader) | 76.9 | 59.2 |
| **R00793** Grand Drizzly Scene ([Undertaker] Attack power increased by landing the final blow of a chain attack; Critical hits fill more of the Art gauge; Dexterity +1) for R00823 (max HP + regen) | 70.4 | 42.7 |

If you'd rather feel the chain bonus, take the first swap: −3.5 points, all of it damage.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel, colors verified

**Score 75.2:** damage 17.3, sustain 59.9, utility 4.0, penalties −6.0. **Why it changed** (was 71.8 with R01060): rally +1 and +2 now stack (≈2.53 bars per fight together), so R00462's rally +1 beside R01949's +2 beats R01060's physical negation, even with two more curses.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Deep B | **R01097** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; HP restored when using medicinal boluses, etc.; Lightning Damage Negation Up |
| Deep G | **R00462** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)* |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |

- **Curses: 3.** `Repeated Evasions Lower Damage Negation` (mild, as on the Sealed Urn). `All Resistances Down` (−3, one copy) makes status buildup land faster. `Reduced Damage Negation for Flask Usages` (−2.5): drink between enemy strings.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R00462 (+1) and R01949 (+2), which stack.
- **Near-ties:**
  - 75.0: swap R01097 and R00462 for **R00467** Deep Polished Drizzly Scene (Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: Ultimate Art Charging Impaired)*) and **R01836** Deep Grand Tranquil Scene ([Undertaker] Executing Art readies Character Skill; Cerulean Hidden Tear in possession at start of expedition *(0)*; Improved Affinity Damage Negation). More damage (23.1), less sustain (54.4), 3 curses.
  - **2 curses (74.8):** swap R00462 for **R02012** Deep Grand Tranquil Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power *(wasted)*; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration). Keeps the rally pair, trades `All Resistances Down` and the flask curse for the milder `Reduced Rune Acquisition`; sustain 55.1. Worth the 0.4 points if status curses worry you.

**Trade-offs:** about 4% less total damage than the Sealed Urn (×1.43 vs ×1.49) and about the same sustain (59.9 vs 59.2: the rally pair makes up for the Sealed Urn's second max HP copy), but 3 curses and no team flask. Use it until you have the Sigils.

## Weapon variants

Weapon-drop variants (twinblade, curved sword, fists) each have their own file. Every loadout in them must carry a Dormant Power for its weapon, since those weapons aren't in Undertaker's default drop pool.

| Weapon | Fit | Best result | Notes |
|---|---|---|---|
| **Single hammer** (Undertaker's Hammer, Marika's Hammer) | Best | Sealed Urn 80.4 | Meta pick. Light chains on hammers are what the chain tags were tuned for. |
| **Dual hammers** (power-stanced) | Good, **same relics** | Sealed Urn 80.4 (identical loadout); Chalice 81.2 | Paired light chains hit more often, so Successive Attacks ramps faster. Two-Armaments stance-breaking and `3+ Hammers` gain value but still don't make the cut, so the Sealed Urn and Urn loadouts are the same as single hammer. The Chalice rises to 81.2, the top dual total, but with 6 curses and 23 less sustain (damage-leaning, below). |
| **Twinblade** | Workable | Sealed Urn 71.0 (sustain 50.5, 1 curse) | Hammer loadout with a Twinblades Dormant Power (R02144) in place of R00851. The starter Urn scores 71.9, but with 4 curses. See [undertaker-successive-twinblade.md](undertaker-successive-twinblade.md). |
| **Curved sword**, Dex swap required | **Weakest** | Sealed Urn 64.6 (sustain 39.3, 2 curses) | The Dormant Power and the Dex swap together push out R00823 and Hex → Trance. The Chalice (69.3) and Urn (68.3) score higher only with 5–6 curses. See [undertaker-successive-curved.md](undertaker-successive-curved.md). |
| **Paired fists** (Caestus, Spiked Caestus, Katar, etc.) | Good | Chalice 75.7 (sustain 53.7, 3 mild curses); Sealed Urn 71.0 (1 curse) | The rally pair moved the pick to the Chalice: R00823 in White, R01158 (Fists Dormant Power plus Hex → Trance) in deep Blue. See [undertaker-successive-fist.md](undertaker-successive-fist.md). |
| Great hammers | Not scored | — | Too slow to keep Successive Attacks up. The character file flags them as off-kit **(unverified)**. |

### Damage-leaning option: Undertaker's Chalice (Normal G Y W / Deep B G Y), dual hammers

**Score 81.2 with dual hammers (79.2 single):** damage 45.7, sustain 36.3, utility 13.0, penalties −13.8. **Why it changed** (was 76.7 / 74.7 with R00545 and R02003): `Ultimate Art Charging Impaired` now costs −3 per copy (shared table; the config used to price it at −10 because the Art buff and Hex ride on the gauge), and a rally +1/+2 pair now stacks. R00467 (rally +1) pairs with R00128's +2, and R01065 brings `Physical Attack Up +4` plus Art gauge on kills; each carries one `Ultimate Art Charging Impaired`. With dual hammers it's now the top total, 0.8 above the Sealed Urn. It has about 44% more total damage (×2.14 vs ×1.49), but 23 points less sustain and 6 curses, so it still isn't the survivability pick. It's here because it carries the chain-finisher tag and fits dual hammers best.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R00467** Deep Polished Drizzly Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Flask HP Restoration)*; Physical Attack Up +3 *(curse: Ultimate Art Charging Impaired)* |
| Deep G | **R01065** Deep Grand Tranquil Scene | Defeating enemies fills more of the Art gauge +1 *(curse: Repeated Evasions Lower Damage Negation)*; Greenspill Crystal Tear in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Ultimate Art Charging Impaired)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 6.** `Ultimate Art Charging Impaired` appears **twice** (R00467 and R01065, −3 each): about 15% less Art gauge gain per copy, so Hex and its +14% Art buff come slower. Auto Charge +3 and R01065's gauge-on-kill offset part of it. Whether two copies compound is **(unverified)**. `Reduced Flask HP Restoration` (−3) weakens every flask. `Reduced Vigor and Arcane` costs ~5% max HP (scored in penalties). `Repeated Evasions Lower Damage Negation` and `Reduced Intelligence and Dexterity` are mild.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** R00467 (+1) and R00128 (+2), which stack.
- No `Executing Art readies Character Skill` and no Flask Also Heals Allies on this loadout: Hex doesn't reset Trance.
- **Near-ties (dual):**
  - 80.8: swap R01299 for **R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2). Strength +2 for Vigor +2: damage 47.7, sustain 33.8.
  - 79.7: swap R01065 for **R02003** Deep Grand Tranquil Scene (Critical hits fill more of the Art gauge +1 *(curse: Reduced Rune Acquisition)*; Spark Aromatic in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*). One `Ultimate Art Charging Impaired` instead of two, still 6 curses.
  - **3 curses (79.4; 77.4 single):** R01931, R01444, **R00823** Dark Night of the Fathom (Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low) in White / R00467 (as above), **R01949** Deep Polished Tranquil Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)*), **R01151** Deep Grand Luminous Scene ([Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies). Damage 18.8, sustain 56.1, utility 11.0, penalties −6.5. It keeps the chain-finisher tag, Hex → Trance and the team flask, with the rally pair; only 1.0 behind the Sealed Urn with dual hammers. Curses: `Reduced Flask HP Restoration`, `Ultimate Art Charging Impaired`, `Repeated Evasions Lower Damage Negation`.

## Unknowns

- **Post-1.03.2 size of `Successive Attacks Boost Attack Power`.** wiki.gg's +5/+6.5/+9% may be pre-nerf. It's in every loadout here because it's locked, so its size moves damage scores, not rankings.
- Whether duplicate `[Undertaker]` chain-finisher or Art-buff copies stack. The model assumes they don't. If they do, the chain tag gains value.
- Trance uptime gained from Hex → Trance and from cooldown reduction (Trance cooldown 14 s; reduction tier sizes unpublished).
- Whether max HP copies really stack. The engine now follows the data tool's `SelfStacking = 1`, a community annotation with no source (`reference/stacking-data.md`). If they don't, R00851 is worth far less and the old R00224 loadout (75.5) is back near the top.
- Night Invader's real size: ×1.07 per kill, up to 4 stacks (×1.31 at the cap). The config still scores the +20% anchor (about 3 kills).
