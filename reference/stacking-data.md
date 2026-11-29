# Stacking and effect sizes: what the data tool says

Checked 2026-11-28 against [ParaphrazeTutorials/nightreign-data-tools](https://github.com/paraphrazetutorials/nightreign-data-tools) at the commit pinned in `scripts/build_lexicon.py` (`dafcb2d`), file `Data/reliquary.json`.

## How much to trust it

- **`SelfStacking`** (copied into `reference/lexicon.json` as `self_stacking`) is a **community annotation, not a game value**. The tool's `RTC.md` defines it as "1 yes, 0 no, 2 unknown", and "unknown" isn't something a game table would hold. Its only job in the tool is to stop you putting the same EffectID in two slots on one side. So it covers **duplicates of one exact effect** (two `Physical Attack Up +2`), not different tiers of one family (`+1` with `+2`).
- **`EffectExtendedDescription`** gives effect sizes as multipliers (`1.04x all sources of physical damage`). They look like SpEffect values, but some rows carry `TODO: verify`, some read "Not Available", and at least one is plainly wrong: `Guard counter is given a boost based on current HP` is described as Sixth Sense's Art-gauge gain. Treat the sizes as good but not authoritative. Where they disagree, prefer the tool's numeric `Data/effectstats.json`.

## Where it agrees with CLAUDE.md

| CLAUDE.md rule | Data tool |
|---|---|
| Attack buffs stack (Physical/element Attack Up, Affinity, Sorceries/Incantations, weapon class, Guard Counters, ISA, Crits) | `SelfStacking = 1` on every one |
| Conditional attack buffs count highest tier only **(unverified)**: grease, `... in Vicinity Improves Attack Power`, `Taking attacks improves attack power`, `3+ X Equipped` | `SelfStacking = 0`: duplicates don't stack |
| `Attack power increased for each Night Invader defeated`: copies don't stack **(unverified)** | `SelfStacking = 0` |
| wiki.gg: `Partial HP Restoration +1` and `+2` stack with each other **(unverified)** | Description: each tier "does not stack with similar effects", except `+1` and `+2` with each other. Duplicates `SelfStacking = 0`. **Adopted:** the pair's multipliers multiply (`RALLY_PAIR`) |
| Rally `+1`/`+2` heal 25% / 35% more | `1.25x` / `1.35x` |
| `Improved Initial Standard Attack` 15% | `1.15x` |
| `Improved Critical Hits` 18% | `1.18x` |
| Guard Counters `+1` / `+2` = 25 / 29% | `1.25x` / `1.29x` |

## Where it disagrees or adds something

1. **Defensive buffs.** CLAUDE.md says damage negation, poise and max HP count highest tier only. The tool marks every negation family (element, affinity, physical, low-HP), `Poise +1..+3`, `Increased Maximum HP`, `Improved Flask HP Restoration` and `Vigor +N` as `SelfStacking = 1`. That's a community claim that duplicates stack, with no source given. **Adopted 2026-11-28:** negation, poise and max HP stack in the engine (`DEFENSE_STACKING`).
2. **`Improved Guard Counters` base tier**: `1.18x`, not CLAUDE.md's 23%. **Adopted:** configs now use `[18, 25, 29]`.
3. **`Physical Attack Up` tiers**: base / +1 / +2 = 4 / 5 / 6% match. The tool has no number for `+3` ("Not Available") and gives `+4` as 10.5%, where CLAUDE.md has +3 = 10.5% and +4 = 12%. The element versions run 4.5 / 5.5 / 6.5 / 10.5 / 12%, which supports CLAUDE.md's +3 and +4 and suggests the tool's physical rows are shifted by one tier.
4. **Element `Attack Power Up` base / +1 / +2** are 4.5 / 5.5 / 6.5%, not the 4 / 5 / 6% of the physical version. **Adopted** (only `wylder_skill` had used 4 / 5 / 6).
5. **Night Invader** is `1.07x` per invader killed, compounding, max 4 stacks (`Data/effectstats.json`; matches the community consensus). The ≈ +20% anchor matches about three invaders (1.07³ ≈ 1.23); the cap is 1.07⁴ ≈ 1.31. Its `EffectExtendedDescription` says `1.05x`, which looks copied from the evergaol row (`1.05x`, max 5 stacks).
6. **"Everything else"** (CLAUDE.md: unknown, assume highest tier only): skill cooldown, Ultimate Art auto charge and FP cost are `SelfStacking = 1`; on-hit Art-gauge gains (crit, kill, guard) and on-crit stamina are `0`.

Other sizes the tool gives, for reference: `Improved Affinity Attack Power` 5 / 8 / 10%; `Improved Sorceries`/`Incantations` 5 / 8.5 / 10%; weapon-class attack power 9%; `3+ X Equipped` 20%; vicinity buffs 12 / 22% for 20 s; grease 10 / 17 / 20% for 30 s; element negation 10 / 15 / 16%; affinity negation 6 / 10.5 / 12%; physical negation `+1` / `+2` 10.5 / 12%; low-HP negation 16% below 40% HP; poise 5 / 10 / 15% less poise damage; max HP 10%; flask 10%.
