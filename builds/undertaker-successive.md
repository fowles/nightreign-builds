# Undertaker: Successive Attacks / Survivability

> Run 2026-11-19 with `scripts/undertaker_successive.py --weapon hammer|dual`; re-run 2026-11-28 on the new relic DB. The best loadout is unchanged (76.5 now that the Necklace's scanner flag is gone); the starter Urn picks up the new rally +2 relic R01949, and the Chalice replaces the sold R00186 with R02003. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights, curse, Dormant Power and vessel tables at the top of the script. Every vessel with a normal Green or White slot was searched with **Glass Necklace (R01931) locked in**. The other two normal slots use the top 60 relics per slot, and the deep side keeps the best 1500 triples. Every loadout must carry rally.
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
| Sealed Undertaker's Urn (wiki.gg colors G B B / Y R R) | **76.5** | 21.0 | 53.5 | 5.0 | −3.0 |
| Sealed Undertaker's Urn (Fextralife colors G G B / Y R R) | 75.5 | 23.0 | 50.5 | 5.0 | −3.0 |
| Undertaker's Chalice | 74.7 | 44.8 | 29.3 | 11.5 | −11.0 |
| Undertaker's Urn | 71.8 | 17.3 | 51.6 | 4.0 | −1.0 |
| Spirit Shelter Grail | 67.9 | 17.3 | 41.2 | 10.0 | −0.5 |

The other vessels have no normal Green or White slot, so the Necklace can't go in. **What the Necklace lock costs:** the best loadout without it is the Undertaker's Goblet at 77.8 (sustain 51.2). That is only 1.3 points more, so locking the Necklace is close to free.

Utility (Art gauge, cooldowns), poise and flat curse penalties are still hand-weighted.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 76.5:** damage 21.0, sustain 53.5, utility 5.0, penalties −3.0. This is the highest sustain of any Necklace loadout.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00224** Deep Polished Burning Scene | Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Poison Resistance *(scored 0)* |

- **Damage:** Night Invader (+20%) × Physical Attack Up +4 (+10.5%) × Art buff (~+7%) × Successive Attacks (~+6%) ≈ +50%.
- **Sustain:** rally +2 (≈2 bars healed per fight), max HP +10% / Vigor +2 / Great Church max HP, continuous regen, low-HP team regen, an extra Trance after every Hex, and Flask Also Heals Allies.
- **Curses: 2, both mild.** Repeated Evasions Lower Damage Negation: Trance replaces the roll with a dash, and she tanks more than she dodges. Reduced Damage Negation for Flask Usages: drink between enemy strings, not in them.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none. (The previous scan flagged R01931's `Successive Attacks Boost Attack Power`; the new scan reads it cleanly.)
- **Rally:** R00162 (+2).
- **Slot colors are disputed** for the Sealed Urn's normal row (wiki.gg G B B, Fextralife G G B). The deep side is the same either way. Under Fextralife's colors, swap **R01299 → R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2) into the second Green slot. That scores 75.5, and you lose Vigor +2 for Strength +2. Check the Relic Rites screen.
- **Unlock:** 4 Sovereign Sigils.
- **Near-ties (76.1):**
  - swap R00224 for **R01349** Deep Grand Burning Scene (Acid Spraymist in possession at start of expedition *(0)*; Improved Lightning Damage Negation +1 *(curse: Reduced Rune Acquisition)*; Physical Attack Up +2). That trades damage for lightning negation and a flask-curse-free loadout.
  - swap R00224 for **R00857** Deep Grand Burning Scene (Improved Flask HP Restoration; Improved Death Blight Resistance +1 *(0)*; Poise +3). Damage 14.4, sustain 57.2, and only 1 curse: the most defensive version.

**Loop:** open with Hex to close the gap. That starts the +14% Art buff, and the deep relic hands you Trance at once. Inside Trance, chain light attacks without stopping: each hit ramps Successive Attacks, and hyperarmor and 30% negation carry you through the boss's string. Every hit you took gets paid back by rally +2 on the next chain. When Trance ends, back off and let the regen effects tick until it's back up (14 s). Auto Charge +3 keeps Hex coming, and Night Invader kills bank +20% for the rest of the run.

**Trade-offs:** no `[Undertaker]` chain-finisher tag. In every vessel it loses to Night Invader or to R00823's sustain:

| Swap tested (Sealed Urn) | Score | Sustain |
|---|---|---|
| R00793 (chain-finisher) for R01299 (Night Invader) | 69.2 | 50.5 |
| R00793 for R00823 (max HP + regen) | 67.9 | 38.0 |

If you'd rather feel the chain bonus, take the first swap: −7.3 points, almost all of it damage.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel, colors verified

**Score 71.8:** damage 17.3, sustain 51.6, utility 4.0, penalties −1.0. Sustain is close to the Sealed Urn's, and the new R01949 brings rally +2. It gives up `Physical Attack Up` for physical negation.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Deep B | **R01097** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; HP restored when using medicinal boluses, etc.; Lightning Damage Negation Up |
| Deep G | **R01949** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Physical attack power increases after using grease items *(conditional)* |
| Deep G | **R01060** Deep Grand Tranquil Scene | [Executor] Slowly Restore HP upon Ability Activation *(wasted on Undertaker)*; Sleep in Vicinity Improves Attack Power *(conditional)*; Improved Physical Damage Negation +1 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 2, both mild.** `Repeated Evasions Lower Damage Negation` (as on the Sealed Urn). `Reduced Intelligence and Dexterity` is near-free on her Str/Faith kit.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** none.
- **Rally:** R01949 (+2).
- **Near-ties:**
  - 71.4: swap R01097 and R01060 for **R00545** Deep Polished Drizzly Scene (Opaline Hardtear in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*) and **R01836** Deep Grand Tranquil Scene ([Undertaker] Executing Art readies Character Skill; Cerulean Hidden Tear in possession at start of expedition *(0)*; Improved Affinity Damage Negation). More damage (23.9), less sustain (46.5).
  - 71.3: swap R01060 for **R01421** Deep Grand Tranquil Scene (HP Restoration upon Hammer Attacks; Critical hits fill more of the Art gauge; Improved Sleep Resistance *(0)*). Only 1 curse.

**Trade-offs:** about 6% less total damage than the Sealed Urn (×1.43 vs ×1.53). Use it until you have the Sigils.

## Weapon variants

Weapon-drop variants (twinblade, curved sword, fists) each have their own file. Every loadout in them must carry a Dormant Power for its weapon, since those weapons aren't in Undertaker's default drop pool.

| Weapon | Fit | Best result | Notes |
|---|---|---|---|
| **Single hammer** (Undertaker's Hammer, Marika's Hammer) | Best | Sealed Urn 76.5 | Meta pick. Light chains on hammers are what the chain tags were tuned for. |
| **Dual hammers** (power-stanced) | Good, **same relics** | Sealed Urn 76.5 (identical loadout); Chalice 76.7 | Paired light chains hit more often, so Successive Attacks ramps faster. Two-Armaments stance-breaking and `3+ Hammers` gain value but still don't make the cut, so the Sealed Urn and Urn loadouts are unchanged. The Chalice rises to 76.7, the highest total here, but with 5 curses and 24 less sustain (damage-leaning, below). |
| **Twinblade** | Workable | Sealed Urn 72.0 (sustain 53.5, 1 curse) | Hammer loadout with a Twinblades Dormant Power (R02144) in place of `Physical Attack Up +4`. See [undertaker-successive-twinblade.md](undertaker-successive-twinblade.md). |
| **Curved sword**, Dex swap required | **Weakest** | Sealed Urn 63.9 (sustain 51.2, 1 curse) | The Dormant Power and the Dex swap together push out Night Invader and Hex → Trance. The Chalice (69.3) and Urn (68.3) score higher only with 5–6 curses. See [undertaker-successive-curved.md](undertaker-successive-curved.md). |
| **Paired fists** (Caestus, Spiked Caestus, Katar, etc.) | Good | Sealed Urn 72.0 (sustain 53.5, 1 curse); Chalice 73.5 (4 curses) | Hammer loadout with a Fists Dormant Power in place of `Physical Attack Up +4`. See [undertaker-successive-fist.md](undertaker-successive-fist.md). |
| Great hammers | Not scored | — | Too slow to keep Successive Attacks up. The character file flags them as off-kit **(unverified)**. |

### Damage-leaning option: Undertaker's Chalice (Normal G Y W / Deep B G Y), dual hammers

**Score 76.7 with dual hammers (74.7 single):** damage 46.8, sustain 29.3, utility 11.5, penalties −11.0. It's now the highest total of any Undertaker loadout here, 0.2 above the Sealed Urn, and has about 42% more total damage (×2.17 vs ×1.53). But it has 24 points less sustain and 5 curses, so it isn't the survivability pick. It's here because it carries the chain-finisher tag and fits dual hammers best.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R00545** Deep Polished Drizzly Scene | Opaline Hardtear in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)* |
| Deep G | **R02003** Deep Grand Tranquil Scene | Critical hits fill more of the Art gauge +1 *(curse: Reduced Rune Acquisition)*; Spark Aromatic in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)* |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 5.** `Reduced Damage Negation for Flask Usages` appears **twice** (R00545 and R02003), so drinking mid-fight is doubly punished. Reduced Vigor and Arcane costs ~5% max HP (scored in penalties). `Reduced Rune Acquisition` and `Reduced Intelligence and Dexterity` are mild.
- **Dormant Powers:** none. **`unverified_effect` flags:** none. **Rally:** R00128 (+2).
- No `Executing Art readies Character Skill` and no Flask Also Heals Allies on this loadout: Hex no longer resets Trance.
- **Near-ties (76.6):**
  - swap R00545 for **R01437** Deep Grand Drizzly Scene (Increased rune acquisition for self and allies *(0)*; Physical Attack Up +3 *(curse: Reduced Dexterity and Faith)*; Improved Death Blight Resistance *(0)*). Drops one of the two flask curses for a Dex/Faith cut, which costs some Faith scaling.
  - swap R02003 for **R02075** Deep Grand Tranquil Scene ([Scholar] Improved Endurance and Dexterity, Reduced Intelligence and Arcane *(wasted)*; Flask Also Heals Allies; Physical Attack Up +3 *(curse: Taking Damage Causes Rot Buildup)*). **Avoid it:** `Taking Damage Causes Rot Buildup` on a build that tanks hits on purpose.
- Chalice normal colors are disputed: Fextralife says R Y Y, which has no slot for the Necklace. Check the game before you build it.

## Unknowns

- **Post-1.03.2 size of `Successive Attacks Boost Attack Power`.** wiki.gg's +5/+6.5/+9% may be pre-nerf. It's in every loadout here because it's locked, so its size moves damage scores, not rankings.
- Whether duplicate `[Undertaker]` chain-finisher or Art-buff copies stack. The model assumes they don't. If they do, the chain tag gains value.
- Trance uptime gained from Hex → Trance and from cooldown reduction (Trance cooldown 14 s; reduction tier sizes unpublished).
- Sealed Urn and Chalice normal-slot colors (see above).
