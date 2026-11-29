# Raider: Fists (Dormant Power Helps Discover Fists)

> Run 2026-11-01 with `scripts/raider_fists.py`. It reuses the scoring engine in `scripts/raider_charged.py` and overrides the coverage, weights and Dormant Power tables at the top of the script. Re-checked 2026-11-28 on the new relic DB: both loadouts were unchanged. Re-run 2026-11-28 with defensive stacking (damage negation, poise and max HP copies now stack and multiply) and the data-tool sizes: the Forgotten Goblet stays on top at 80.1 (top score 80.7, was 71.5), now with three max-HP copies (R00813 and R01257 join R00823), and the Raider's Goblet alternative rises to 76.5. Rules from CLAUDE.md:
> - Attack buffs stack and multiply. Weapon-class buffs each cover only their class's share of damage.
> - **Self-sustain is one effective-HP product:** eHP = (1 + max HP) × (1 + heals ÷ budget) ÷ damage taken. Max HP, negation and poise copies stack and multiply; heals count highest tier only.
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

**Fist relics don't make the cut.** You own 13 relics with fist effects: `Improved Fist Attack Power` ×4, `3+ Fists Equipped` ×2, `HP Restoration upon Fist Attacks` ×4, and `FP Restoration upon Fist Attacks` ×3. Each is worth only about 2–5 points, because it covers just the fist share of damage and its size is guessed. None of them beats the rally, max HP and negation relics for a slot. The fist identity comes from the Dormant Power and the weapon you pick up, not from relic stats. Carrying the Dormant Power costs about **10 points** against the charged-sustain build on the same vessel (90.7 → 80.7, the same loadout with R00370 in place of R00851's fourth max-HP copy and Physical Attack Up +2).

Best loadout per vessel (all carry rally and a Fists Dormant Power):

| Vessel | Total | Damage | Sustain | Utility | Penalties |
|---|---|---|---|---|---|
| Forgotten Raider's Goblet | 80.7 | 13.8 | 72.0 | 5.5 | −10.5 |
| Raider's Goblet | 76.5 | 13.8 | 62.7 | 5.5 | −5.4 |
| Soot-Covered Raider's Urn | 71.0 | 8.0 | 54.0 | 10.0 | −1.0 |
| Raider's Chalice | 69.6 | 13.8 | 55.9 | 5.5 | −5.6 |
| Scadutree Grail | 67.9 | 8.0 | 59.9 | 0.5 | −0.5 |
| Raider's Urn | 67.2 | 15.8 | 61.5 | 0.5 | −10.5 |
| Sealed Raider's Urn | 64.4 | 15.8 | 44.7 | 8.5 | −4.5 |
| Giant's Cradle Grail | 64.1 | 13.0 | 52.6 | 6.0 | −7.5 |
| Decrepit Raider's Goblet | 62.5 | 26.1 | 36.4 | 7.0 | −7.1 |
| Spirit Shelter Grail | 62.1 | 15.8 | 49.4 | 8.0 | −11.0 |
| Sacred Erdtree Grail | — | | | | |

Sacred Erdtree Grail can't run this build: you own no yellow Fists Dormant Power relic.

**What changed:** max-HP copies now stack and multiply, so **R00813** Night of the Fathom (Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies) now pays next to R00823, and R01257's max-HP line adds a third copy. The Forgotten Goblet rose from 71.5 to 80.7 and the Raider's Goblet from 70.7 to 76.5. The previous pick (R00156, R00823, R00783 / R01860, R00594, R00162) still scores 71.5: one max-HP copy. The Forgotten Goblet row is the vessel's top score; the pick below is a 4-curse version 0.6 behind it.

Utility (Art gauge, cooldowns), poise, stance-breaking and flat curse penalties are still hand-weighted.

## Best: Forgotten Raider's Goblet (Normal Y B R / Deep R G W)

**Score 80.1:** damage 13.8, sustain 69.9, utility 5.5, penalties −9.0. This is the charged-sustain pick with the Fists Dormant Power in place of R01860. It's 0.6 behind the vessel's top score (80.7, below), with rally +2 instead of +1 and no duplicate curse.

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Deep R | **R00162** Deep Polished Burning Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Repeated Evasions Lower Damage Negation)*; Max HP increased for each great enemy defeated at a Great Church. |
| Deep G | **R01257** Deep Grand Tranquil Scene | Physical Attack Up +4 *(curse: Lower Attack When Below Max HP)*; Increased Maximum HP *(curse: Reduced Rune Acquisition)*; Improved Affinity Damage Negation +1 *(curse: Reduced Strength and Intelligence)* |
| Deep W | **R00370** Deep Polished Burning Scene | **Dormant Power Helps Discover Fists**; Reduced FP Consumption |

- **Curses: 4.**
  - Lower Attack When Below Max HP (−5): a real cost, since Raider is rarely at full HP.
  - Reduced Strength and Intelligence (−2.5): Strength is Raider's S stat.
  - Reduced Rune Acquisition (−1), Repeated Evasions Lower Damage Negation (−0.5, only on chained dodges).
  - No `Taking Damage` buildup, no Ultimate Art Charging Impaired.
- **Dormant Powers:** one, **Fists** (R00370).
- **`unverified_effect` flags:** none.
- **Rally:** R00162 (+2).
- **Fists Dormant Power swaps:** R01158 Deep Grand Drizzly Scene ([Undertaker] Executing Art readies Character Skill *(wasted on Raider)*; FP Restoration upon Flail Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Fists**) or R01350 Deep Grand Burning Scene ([Revenant] Increased Max FP upon Ability Activation *(wasted on Raider)*; Improved Perfuming Arts +1 *(off-focus, 0)*; **Dormant Power Helps Discover Fists**) tie at 80.1 in the Deep W slot. All three carry nothing else Raider uses.
- **Top score on the vessel (80.7, 4 curses, one doubled):** the Fists Dormant Power moves to Deep R (R00370, R01350 or R02142) and R02012 Deep Grand Tranquil Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Partial HP Restoration upon Post-Damage Attacks +1 *(curse: Reduced Rune Acquisition)*; Improved Flask HP Restoration) takes Deep W. It adds the Retaliate debuff and flask healing, but rally drops to +1 and Reduced Rune Acquisition doubles up. R02142: [Ironeye] Character Skill Inflicts Heavy Poison Damage on Poisoned Enemies *(wasted on Raider)*; **Dormant Power Helps Discover Fists**; Lightning Attack Power Up +2 *(off-focus, 0)*.
- **2-curse version (77.6):** the previous pick with R00813 in place of R00783. That's R00156 / R00823 / R00813 + **R01860** Deep Grand Burning Scene ([Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP) / **R00594** Deep Polished Tranquil Scene (**Dormant Power Helps Discover Fists**; Holy Attack Power Up +3 *(off-focus, 0)* *(curse: Reduced Dexterity and Faith)*) / R00162. Both curses are near-free (Dex is C, but some fists scale partly on Dex). It gives up `Physical Attack Up +4` and the third max-HP copy for the Retaliate debuff and low-HP negation, and drops `Lower Attack When Below Max HP` and the Strength curse. 2.5 points behind: a fair pick if those two curses bother you in play.

**Loop:** open on the Greataxe and Retaliate through boss strings. When a fist drops, two-hand it. Its fast chains after each hit taken refill HP through rally +2, and three stacked max-HP copies, regen and affinity negation cover the stretches where Fighter's Resolve keeps you low. Night Invader kills bank +20% for the rest of the run.

**Trade-offs:** the most survivable fist loadout, but damage is thin: Night Invader plus one `Physical Attack Up +4`, which `Lower Attack When Below Max HP` partly cancels whenever you're hurt. No fist attack power. It gives up R01860's Retaliate debuff and low-HP negation for the Dormant Power.

## Alternative: Raider's Goblet (Normal R B Y / Deep R B Y), low-curse

**Score 76.5:** damage 13.8, sustain 62.7, utility 5.5, penalties −5.4. It trails the best by 3.6 points, with 2 curses against 4 and no `Lower Attack When Below Max HP`. It's the previous alternative with R00813 in place of R00783 (70.7 → 76.5).

| Slot | Relic | Effects (curse attached) |
|---|---|---|
| Normal R | **R00813** Night of the Fathom | Increased Maximum HP; Flask Also Heals Allies; Items confer effect to all nearby allies |
| Normal B | **R00823** Dark Night of the Fathom | Increased Maximum HP; Continuous HP Recovery; Slowly restore HP for self and nearby allies when HP is low |
| Normal Y | **R00156** Polished Luminous Scene | Attack power increased for each Night Invader defeated; Ultimate Art Auto Charge +3 |
| Deep R | **R01860** Deep Grand Burning Scene | [Raider] Hit With Character Skill to Reduce Enemy Attack Power; Opaline Bubbletear in possession at start of expedition *(scored 0)*; Improved Damage Negation at Low HP |
| Deep B | **R01158** Deep Grand Drizzly Scene | [Undertaker] Executing Art readies Character Skill *(wasted on Raider)*; FP Restoration upon Flail Attacks *(off-focus, 0)*; **Dormant Power Helps Discover Fists** |
| Deep Y | **R00128** Deep Polished Luminous Scene | Partial HP Restoration upon Post-Damage Attacks +2 *(curse: Reduced Vigor and Arcane)*; Physical Attack Up +4 *(curse: Reduced Intelligence and Dexterity)* |

- **Curses: 2.** Reduced Vigor and Arcane is a real cost: Vigor is A, and it's scored as about −5% max HP inside the eHP product (Arcane is free). Reduced Intelligence and Dexterity is near-free, with a small Dex cost on Dex-scaling fists.
- **Dormant Powers:** one, **Fists** (R01158).
- **`unverified_effect` flags:** none.
- **Rally:** R00128 (+2).

**Loop:** the same as the best loadout, with R01860's Retaliate debuff (−13% enemy damage for 13 s) and low-HP negation.

**Trade-offs:** two max-HP copies against three, and about 5% less max HP from the Vigor curse. No affinity negation.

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
