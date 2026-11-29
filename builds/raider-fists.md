# Raider: Fists (Dormant Power Helps Discover Fists)

> Run 2026-11-01 with `scripts/raider_fists.py`. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights and Dormant Power tables at the top of the script. Re-checked 2026-11-28 on the new relic DB: both loadouts were unchanged. Re-run 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now stack and multiply) and the data-tool sizes: the Forgotten Goblet stays on top at 80.1 (top score 80.7, was 71.5), now with three max-HP copies (R00813 and R01257 join R00823), and the Raider's Goblet alternative rises to 76.5. Re-scored 2026-11-29 after the shared curse table (melee/ranged split), which also picks up the `Partial HP Restoration +1`/`+2` stacking rule: the Forgotten Goblet pick is now R00162 + R02012 (the rally pair) with R00370 (80.1 → 83.8, 2 curses): R02012's rally +1 now stacks with R00162's +2, so it takes R01257's slot. The curse table itself didn't move the pick; it sinks the old top score's doubled `Reduced Rune Acquisition` (now −6). Re-run 2026-11-29 with the joint six-slot local search (greedy seeds, then the best single and two-slot swaps across both sides, every candidate scored exactly; not proven optimal), which replaced the split normal/deep search: the Forgotten Goblet pick is unchanged, the Raider's Goblet alternative takes R00535 + R00266 on the deep side (76.5 → 77.2), and the Scadutree Grail only swaps to a tied Fists Dormant Power relic (67.9 either way). Rules from CLAUDE.md:
> - Attack buffs stack and multiply. Weapon-class buffs each cover only their class's share of damage.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken. Max HP, negation and poise copies stack and multiply; heals count highest tier only, except rally +1 and +2, which stack (≈ 2.53 bars).
> - Damage and sustain share one scale: 0.4 points per 1% of total damage or of effective HP.
> - Stamina is worth 0, including the stamina half of the `[Raider]` Retaliate buff.
> - Meta anchors: Night Invader ≈ +20% damage. Rally is non-negotiable, and every vessel's best loadout carries it.
>
> **Hard requirement (your rule):** every loadout carries at least one `Dormant Power Helps Discover Fists`. Any other Dormant Power is scored −8, including heavy classes like Greataxes, because it dilutes the fist pool. Extra Fists copies are neutral; whether they stack is unknown.
>
> **Meta check:** I found no Raider fist guide. Current Raider guides all favor Colossal Weapons. Fists are the fastest weapon class, come in pairs, and equip both hands when two-handed (Mobalytics). This build is off-meta, and every fist-specific size below is a guess.
>
> | Model input | Value | Note |
> |---|---|---|
> | Damage coverage: all | 1.0 | Fists, Retaliate and Totem Stela are all physical |
> | Weapon share: Fist / Greataxe | 0.6 / 0.15 | Guess. The Greataxe is carried until a fist drops. Colossal, Great Hammer and Colossal Sword buffs are 0 |
> | Coverage: skill (Retaliate) / crit / initial light attack | 0.15 / 0.05 / 0.04 | Guess. Retaliate is a punch, but it's a skill: fist buffs are assumed not to apply **(unverified)** |
> | `Improved Fist Attack Power` | +10% on the fist share | Size guessed, like other weapon classes |
> | `Improved Attack Power with 3+ Fists Equipped` | +3% on the fist share | Guess: ~10% × 0.3 chance of holding 3 fists, even with the Dormant Power |
> | `HP Restoration upon Fist Attacks` | 0.3 max-HP bars per fight | Guess: many fast hits × 0.6 coverage |
> | `FP Restoration upon Fist Attacks` | 0.5 points | Hand-weighted. Raider spends little FP |
> | Stance-breaking, two-handing / two armaments | 2 points each | Hand-weighted. Unknown which one paired fists trigger |
> | `[Raider]` Retaliate attack buff | +10% × 0.5 uptime = 5% | Same as the charged build |
> | `[Raider] Hit With Character Skill to Reduce Enemy Attack Power` | 5.2% negation of all damage | −13% × 0.4 uptime (guess) |
> | Incoming damage mix | physical 0.6; fire, holy, lightning, magic 0.1 each | Guess |
> | Fight HP budget | 3.0 max-HP bars | Guess |
> | Ally factor | 0.5 per ally, 2 allies | Guess |
>
> Character reference: [characters/raider.md](../characters/raider.md). Sister build: [raider-charged-sustain.md](raider-charged-sustain.md).

**Goal:** Raider starts on his Greataxe while the Fists Dormant Power steers drops toward fists (Caestus, Spiked Caestus, Star Fist, Iron Ball, Katar). Once one drops, he two-hands it for fast strike chains between Retaliate counters. Every quick hit after taking damage triggers rally.

**Fist relics don't make the cut.** You own 13 relics with fist effects: `Improved Fist Attack Power` ×4, `3+ Fists Equipped` ×2, `HP Restoration upon Fist Attacks` ×4, and `FP Restoration upon Fist Attacks` ×3. Each is worth only about 2–5 points, because it covers just the fist share of damage and its size is guessed. None of them beats the rally, max HP and negation relics for a slot. The fist identity comes from the Dormant Power and the weapon you pick up, not from relic stats. Carrying the Dormant Power costs about **10 points** against the charged-sustain build on the same vessel (its 3-curse 93.5 version → 83.8, the same loadout with R00370 in place of R00851's third max-HP copy and Physical Attack Up +2; its 6-curse top pick scores 94.5).

Best loadout per vessel (all carry rally and a Fists Dormant Power):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 83.8 | 8.0 | 71.8 | 5.5 | −1.5 |
| Raider's Goblet | 77.2 | 8.0 | 66.2 | 5.5 | −2.5 |
| Soot-Covered Raider's Urn | 71.0 | 8.0 | 54.0 | 10.0 | −1.0 |
| Raider's Urn | 70.5 | 10.0 | 54.0 | 8.5 | −2.0 |
| Raider's Chalice | 69.6 | 13.8 | 55.9 | 5.5 | −5.6 |
| Scadutree Grail | 67.9 | 8.0 | 59.9 | 0.5 | −0.5 |
| Sealed Raider's Urn | 65.2 | 28.1 | 47.1 | 0.5 | −10.6 |
| Giant's Cradle Grail | 65.1 | 13.0 | 52.6 | 6.0 | −6.5 |
| Spirit Shelter Grail | 63.5 | 10.0 | 47.5 | 8.0 | −2.0 |
| Decrepit Raider's Goblet | 62.5 | 26.1 | 36.4 | 7.0 | −7.1 |
| Sacred Erdtree Grail | — | | | | |

Sacred Erdtree Grail can't run this build: you own no yellow Fists Dormant Power relic.

**What changed (2026-11-29):** two rules moved the picks.
- **Rally +1 and +2 stack** (≈ 2.53 bars a fight, against 2.025 for +2 alone). The Forgotten Goblet, Raider's Urn (67.2 → 70.5) and Spirit Shelter Grail (62.1 → 63.5) now carry both R00162 (or R01949) and R02012. The Sealed Urn (64.4 → 65.2) pairs R00128 with R00467.
- **The shared curse table.** Two `Reduced Rune Acquisition` copies now cost −6 (one costs −1), against −3 before, so the last file's top score (R00370 / R01257 / R02012 on the deep side) drops from 80.7 to 77.7. `Ultimate Art Charging Impaired` dropped from −4 to −3, which lifts the Giant's Cradle Grail (64.1 → 65.1, same relics) and, with the rally pair, puts R00467 into the Sealed Urn. The pick's own two curses cost the same as before.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 83.8:** damage 8.0, sustain 71.8, utility 5.5, penalties −1.5. The vessel's top score: the [charged-sustain](raider-charged-sustain.md) build's 3-curse version with the Fists Dormant Power in place of R00851, carrying the rally pair with only 2 curses.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep G | **R02012** Deep Grand Tranquil Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration |
| Deep W | **R00370** Deep Polished Burning Scene (Red) | **Dormant Power Helps Discover Fists**; Reduced FP Consumption |

- **Curses: 2, no duplicates.**
  - Reduced Rune Acquisition (−1, one copy), Repeated Evasions Lower Damage Negation (−0.5, only on chained dodges).
  - No `Taking Damage` buildup, no Ultimate Art Charging Impaired, no `Lower Attack When Below Max HP`, no Strength loss.
- **Dormant Powers:** one, **Fists** (R00370).
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2) and R02012 (+1), stacking.
- **Fists Dormant Power swaps:** R01158 Deep Grand Drizzly Scene ([Undertaker] Executing Art readies Character Skill *(wasted on Raider)*; FP Restoration upon Flail Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Fists**), R01350 Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Raider)*; Improved Perfuming Arts +1 *(off-focus, 0)*; **Dormant Power Helps Discover Fists**) or R02142 Deep Grand Burning Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Raider)*; **Dormant Power Helps Discover Fists**; Lightning Attack Power Up +2 *(off-focus, 0)*) tie at 83.8 in the Deep W slot. All four carry nothing else Raider uses.
- **Previous picks:** the last file's pick (R00162 / R01257 / R00370 on the deep side: `Physical Attack Up +4` and a third max-HP copy, with `Lower Attack When Below Max HP`, a Strength curse and Reduced Rune Acquisition) still scores 80.1. Its top score (R00370 / R01257 / R02012) now scores 77.7.
- **2-curse version with the Retaliate debuff on R01860 (77.6):** R00156 / R00823 / R00813 + **R01860** Deep Grand Burning Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP) / **R00594** Deep Polished Tranquil Scene (**Dormant Power Helps Discover Fists**; Holy Attack Power Up +3 *(off-focus, 0)* *(curse: Reduced Dexterity and Faith)*) / R00162. Superseded: the pick has as many curses and the rally pair.

**Loop:** open on the Greataxe and Retaliate through boss strings (R02012 then cuts that enemy's damage 13% for 13 s). When a fist drops, two-hand it. Its fast chains after each hit taken refill HP through the rally pair, and two stacked max-HP copies, regen and improved flasks cover the stretches where Fighter's Resolve keeps you low. Night Invader kills bank +20% for the rest of the run.

**Trade-offs:** the most survivable fist loadout, but damage is thin: Night Invader alone, no `Physical Attack Up` and no fist attack power. It gives up R00851's third max-HP copy and `Physical Attack Up +2` for the Dormant Power.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y)

**Score 77.2:** damage 8.0, sustain 66.2, utility 5.5, penalties −2.5. It trails the best by 6.6 points, with 2 curses as well. The joint search replaced the previous alternative's R01860 and R00128 with R00535 and R00266 (76.5 → 77.2): the Retaliate debuff and rally +2 move onto one relic, and physical negation replaces `Physical Attack Up +4` and the Vigor curse.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R00535** Deep Polished Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Continuous HP Loss)* |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill *(wasted on Raider)*; FP Restoration upon Flail Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Fists** |
| Deep Y | **R00266** Deep Polished Luminous Scene | Improved Sorceries *(off-focus, 0)*; Improved Physical Damage Negation +2 *(curse: Reduced Dexterity and Faith)* |

- **Curses: 2, no duplicates.** Continuous HP Loss (−2) is offset by R00823's `Continuous HP Recovery`; without that regen it would be debilitating. Reduced Dexterity and Faith is near-free (−0.5), with a small Dex cost on Dex-scaling fists.
- **Dormant Powers:** one, **Fists** (R01158).
- **`unverified_effect` flags:** none.
- **Rally:** R00535 (+2).
- **Runner-up (76.9, 2 curses):** **R00191** Deep Polished Luminous Scene ([Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Raider)*; Increased Maximum HP *(curse: All Resistances Down)*) in Deep Y: a third max-HP copy for All Resistances Down.
- **Damage-leaning version (76.5, 2 curses):** the previous pick, **R01860** Deep Grand Burning Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP) / R01158 / **R00128** Deep Polished Luminous Scene (Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)*). Damage 13.8 from `Physical Attack Up +4`, but the Vigor curse costs about 5% max HP.

**Loop:** the same as the best loadout, with R00535's Retaliate debuff (−13% enemy damage for 13 s) and physical negation +2 from R00266. R00823's regen pays for R00535's HP drain.

**Trade-offs:** rally +2 alone against the pair, and no improved flasks, so about 6 sustain points less. Damage is as thin as the pick's: Night Invader alone.

## Unknowns

- **Every fist size is a guess:** `Improved Fist Attack Power`, `3+ Fists`, and `HP Restoration upon Fist Attacks` per hit. If fist relics turn out much stronger than other weapon-class buffs, R01600 (Improved Fist Attack Power; Improved Dragon Cult Incantations; Intelligence +2) and R00119 (HP Restoration upon Fist Attacks; Partial HP Restoration upon Post-Damage Attacks) become the first fist relics worth a slot.
- **The fist drop rate:** how often the Dormant Power delivers a fist, and how early. The 0.6 fist share is a guess.
- **Whether multiple Fists Dormant Powers stack.** The search never needed two.
- **Retaliate:** whether fist attack buffs apply to it, since it's a punch. Assumed not.
- **Stance-breaking:** which effect paired fists trigger, two-handing or two armaments.
- **Fist availability for Raider:** whether fists drop with his preferred affinities and Str scaling.
- **Vessel slot colors** come from the game's chalice table (reference/vessels.json). Check them against the in-game Relic Rites screen if something looks off.

## Sources

- https://maxroll.gg/elden-ring-nightreign/characters/raider-character-guide
- https://mobalytics.gg/elden-ring-nightreign/wiki/fists
- https://eldenring.wiki.gg/wiki/Nightreign:Weapons
