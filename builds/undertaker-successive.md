# Undertaker: Successive Attacks / Survivability

> Run 2026-11-19 with `scripts/undertaker_successive.py --weapon hammer|dual|twinblade|curved|fist`. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights, curse, Dormant Power and vessel tables at the top of the script. Every vessel with a normal Green or White slot was searched with **Glass Necklace (R01931) locked in**. The other two normal slots use the top 60 relics per slot, and the deep side keeps the best 1500 triples. Every loadout must carry rally.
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
| Sealed Undertaker's Urn (wiki.gg colors G B B / Y R R) | **76.0** | 21.0 | 53.5 | 5.0 | −3.5 |
| Sealed Undertaker's Urn (Fextralife colors G G B / Y R R) | 75.0 | 23.0 | 50.5 | 5.0 | −3.5 |
| Undertaker's Chalice | 73.0 | 36.6 | 33.3 | 10.0 | −7.0 |
| Undertaker's Urn | 68.6 | 16.4 | 53.2 | 5.0 | −6.0 |
| Spirit Shelter Grail | 63.3 | 16.4 | 41.9 | 11.0 | −6.0 |

The other vessels have no normal Green or White slot, so the Necklace can't go in. **What the Necklace lock costs:** the best loadout without it is the Undertaker's Goblet at 77.8 (sustain 51.2). That is only 1.8 points more, so locking the Necklace is close to free.

Utility (Art gauge, cooldowns), poise and flat curse penalties are still hand-weighted.

## Best: Sealed Undertaker's Urn (Normal G B B / Deep Y R R)

**Score 76.0:** damage 21.0, sustain 53.5, utility 5.0, penalties −3.5. This is the highest sustain of any Necklace loadout.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag: unverified effect)*; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal B | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted on Undertaker)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep Y | **R01151** Deep Grand Luminous Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Hammer Attacks; Flask Also Heals Allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep R | **R00224** Deep Polished Burning Scene | Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Poison Resistance *(scored 0)* |

- **Damage:** Night Invader (+20%) × Physical Attack Up +4 (+10.5%) × Art buff (~+7%) × Successive Attacks (~+6%) ≈ +50%.
- **Sustain:** rally +2 (≈2 bars healed per fight), max HP +10% / Vigor +2 / Great Church max HP, continuous regen, low-HP team regen, an extra Trance after every Hex, and Flask Also Heals Allies.
- **Curses: 2, both mild.** Repeated Evasions Lower Damage Negation: Trance replaces the roll with a dash, and she tanks more than she dodges. Reduced Damage Negation for Flask Usages: drink between enemy strings, not in them.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** R01931's `Successive Attacks Boost Attack Power`. It's the fixed effect of a Remembrance relic, so the flag is almost certainly a scanner miss, not a wrong read.
- **Rally:** R00162 (+2).
- **Slot colors are disputed** for the Sealed Urn's normal row (wiki.gg G B B, Fextralife G G B). The deep side is the same either way. Under Fextralife's colors, swap **R01299 → R01101** Grand Tranquil Scene (Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2) into the second Green slot. That scores 75.0, and you lose Vigor +2 for Strength +2. Check the Relic Rites screen.
- **Unlock:** 4 Sovereign Sigils.
- **Near-tie (75.6):** swap R00224 for **R01349** Deep Grand Burning Scene (Acid Spraymist in possession at start of expedition *(0)*; Improved Lightning Damage Negation +1 *(curse: Reduced Rune Acquisition)*; Physical Attack Up +2). That trades damage for lightning negation and a flask-curse-free loadout.

**Loop:** open with Hex to close the gap. That starts the +14% Art buff, and the deep relic hands you Trance at once. Inside Trance, chain light attacks without stopping: each hit ramps Successive Attacks, and hyperarmor and 30% negation carry you through the boss's string. Every hit you took gets paid back by rally +2 on the next chain. When Trance ends, back off and let the regen effects tick until it's back up (14 s). Auto Charge +3 keeps Hex coming, and Night Invader kills bank +20% for the rest of the run.

**Trade-offs:** no `[Undertaker]` chain-finisher tag. In every vessel it loses to Night Invader or to R00823's sustain:

| Swap tested (Sealed Urn) | Score | Sustain |
|---|---|---|
| R00793 (chain-finisher) for R01299 (Night Invader) | 68.7 | 50.5 |
| R00793 for R00823 (max HP + regen) | 67.4 | 38.0 |

If you'd rather feel the chain bonus, take the first swap: −7.3 points, almost all of it damage.

## Alternative: Undertaker's Urn (Normal B G G / Deep B G G), starter vessel, colors verified

**Score 68.6:** damage 16.4, sustain 53.2, utility 5.0, penalties −6.0. Sustain matches the Sealed Urn. It gives up `Physical Attack Up` and rally +2 for rally +1 with physical negation.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal G | **R01101** Grand Tranquil Scene | Improved Frenzied Flame Incantations *(off-focus, 0)*; Attack power increased for each Night Invader defeated; Strength +2 |
| Deep B | **R01097** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; HP restored when using medicinal boluses, etc.; Lightning Damage Negation Up |
| Deep G | **R00462** Deep Polished Tranquil Scene | Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Damage Negation for Flask Usages)*; Improved Physical Damage Negation +1 *(curse: All Resistances Down)* |
| Deep G | **R01421** Deep Grand Tranquil Scene | HP Restoration upon Hammer Attacks; Critical hits fill more of the Art gauge; Improved Sleep Resistance *(scored 0)* |

- **Curses: 2.** Reduced Damage Negation for Flask Usages (mild). All Resistances Down (−3): status-heavy Deep of Night bosses will proc more on you.
- **Dormant Powers:** none.
- **`unverified_effect` flags:** R01931 (as above).
- **Rally:** R00462 (+1).
- Tied at 68.6: swap R01421 for **R00246** Deep Polished Tranquil Scene (Improved Damage Negation at Low HP; Improved Affinity Damage Negation). Slightly more sustain, but no hammer-hit healing.

**Trade-offs:** about 8% less total damage than the Sealed Urn (×1.41 vs ×1.53). Use it until you have the Sigils.

## Weapon variants

| Weapon | Fit | Best result | Notes |
|---|---|---|---|
| **Single hammer** (Undertaker's Hammer, Marika's Hammer) | Best | Sealed Urn 76.0 | Meta pick. Light chains on hammers are what the chain tags were tuned for. |
| **Dual hammers** (power-stanced) | Good, **same relics** | Sealed Urn 76.0 (identical loadout) | Paired light chains hit more often, so Successive Attacks ramps faster. Two-Armaments stance-breaking and `3+ Hammers` gain value but still don't make the cut, so the Sealed Urn and Urn loadouts are unchanged. The Chalice rises to 75.0 (damage-leaning, below). |
| **Twinblade / curved sword** with the `[Undertaker]` Dex swap | **Poor fit for survivability** | Chalice 75.6 / 77.1, but sustain only 39.6 | The search reaches that total only by stacking `Physical Attack Up` relics with Str-reducing curses: **6 curses**, including `Lower Attack When Below Max HP`, plus the Dex swap's Vigor −5 / Faith −13. On the Sealed Urn the search keeps the hammer loadout. It needs a blade drop, and the +12% Dex-swap gain is a guess. Skip it. |
| **Paired fists** (Caestus, Spiked Caestus, Katar, etc.) | **Good**, same top loadout | Sealed Urn 75.0 (identical relics); Chalice 74.9 with sustain 48.4 | Fast paired jabs keep Successive Attacks and the chain-finisher up. **None of the fist relics you own make any loadout** (`Improved Fist Attack Power`, `3+ Fists`, `HP Restoration upon Fist Attacks`). The Sealed Urn loses only the hammer FP effect (−1). The one fist-specific pick is the Fists Dormant Power on R01158. Needs a fist drop, and no guide covers fists on Undertaker, so how her moveset and Trance work with them is **unverified**. |
| Great hammers | Not scored | — | Too slow to keep Successive Attacks up. The character file flags them as off-kit **(unverified)**. |

### Damage-leaning option: Undertaker's Chalice (Normal G Y W / Deep B G Y), dual hammers

**Score 75.0 with dual hammers (73.0 single):** damage 38.6, sustain 33.3, utility 10.0, penalties −7.0. That's about 29% more total damage than the Sealed Urn (×1.97 vs ×1.53) but 20 points less sustain, so it isn't the survivability pick. It's here because it carries the chain-finisher tag and fits dual hammers best.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R01299** Grand Drizzly Scene | [Raider] Duration of Ultimate Art extended *(wasted)*; Attack power increased for each Night Invader defeated; Vigor +2 |
| Deep B | **R00545** Deep Polished Drizzly Scene | Opaline Hardtear in possession at start of expedition *(0)*; Physical Attack Up +4 *(curse: Reduced Damage Negation for Flask Usages)* |
| Deep G | **R00186** Deep Polished Tranquil Scene | Flask Also Heals Allies; Attack power up when facing poison-afflicted enemy |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 3.** Reduced Vigor and Arcane costs ~5% max HP (scored in penalties). The others are mild.
- **Dormant Powers:** none. **Flags:** R01931. **Rally:** R00128 (+2).
- No `Executing Art readies Character Skill` on this loadout: Hex no longer resets Trance.
- Chalice normal colors are disputed: Fextralife says R Y Y, which has no slot for the Necklace. Check the game before you build it.

### Fist option: Undertaker's Chalice (Normal G Y W / Deep B G Y), paired fists

**Score 74.9:** damage 19.2, sustain 48.4, utility 10.0, penalties −2.7. With fists, the Chalice is a real survivability pick, unlike the damage-leaning hammer version. It carries the chain-finisher tag, max HP plus regen, rally +2, and Hex → Trance, with only 2 curses.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal G | **R01931** Glass Necklace | [Undertaker] Activating Ultimate Art increases attack power; Successive Attacks Boost Attack Power *(scanner flag)*; Ultimate Art Auto Charge +3 |
| Normal Y | **R01444** Grand Luminous Scene | [Undertaker] Attack power increased by landing the final blow of a chain attack; Improved Stance-Breaking when Wielding Two Armaments; Character Skill Cooldown Reduction +3 |
| Normal W | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill; FP Restoration upon Flail Attacks *(0)*; **Dormant Power Helps Discover Fists** |
| Deep G | **R00186** Deep Polished Tranquil Scene | Flask Also Heals Allies; Attack power up when facing poison-afflicted enemy |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 2.** Reduced Vigor and Arcane costs ~5% max HP (scored). Reduced Intelligence and Dexterity is near-free, though Dex matters slightly on fists.
- **Dormant Powers: Fists (R01158).** Scored **+3**, not neutral: Undertaker's default drop pool is hammers, so this raises fist availability, the same reasoning as the Duchess twinblade build. If you count it as neutral, R01097 (Hex → Trance; boluses; Lightning Damage Negation Up, no Dormant Power) takes the slot instead, and the loadout scores about 72–73.
- **Flags:** R01931. **Rally:** R00128 (+2).
- Chalice normal colors are disputed (Fextralife R Y Y would have no slot for the Necklace).
- **Starter-vessel version (Undertaker's Urn, 70.1):** the Urn alternative above, with R01097 swapped for R01158 (Fists Dormant Power) and R01421 for R00246.

**Loop:** start on the hammer until fists drop, then the same Trance → chain → rally rhythm. Paired fist strings are long, so the chain-finisher and Successive Attacks stay up nearly all the time. Fists reach less far than hammers, so lean on Hex to close the gap.

## Unknowns

- **Post-1.03.2 size of `Successive Attacks Boost Attack Power`.** wiki.gg's +5/+6.5/+9% may be pre-nerf. It's in every loadout here because it's locked, so its size moves damage scores, not rankings.
- Whether duplicate `[Undertaker]` chain-finisher or Art-buff copies stack. The model assumes they don't. If they do, the chain tag gains value.
- Trance uptime gained from Hex → Trance and from cooldown reduction (Trance cooldown 14 s; reduction tier sizes unpublished).
- Sealed Urn and Chalice normal-slot colors (see above).
