# CLAUDE_TODO

- `reference/stacking-data.md` compares the data tool's stacking flags and effect sizes with CLAUDE.md. Open decisions, not yet applied to the scoring:
  - The tool says duplicate damage negation, poise and max HP effects stack (community annotation, no source). CLAUDE.md and the engine say highest tier only.
  - The tool gives `Improved Guard Counters` base as 18%; configs use 23%.
  - Element `Attack Power Up` base / +1 / +2 are 4.5 / 5.5 / 6.5% in the tool, not 4 / 5 / 6%.
- Regen builds after the vessel colors moved to game data (`reference/vessels.json`). Stored loadouts that no longer match: `Decrepit Ironeye's Goblet` deep is B B G, not B G G (ironeye-affinity/isa/poison); `Sealed Undertaker's Urn` normal is G G B, not G B B, and the `(Fextralife colors)` duplicate vessel is gone (all four undertaker-successive files). Their writeups mention "Fextralife colors G G B" and need the vessel name updated. Recluse's Decrepit Goblet (R R B, was Y Y B) and Scholar's Forgotten Goblet deep (R G W, was Y G W) changed too, but no build uses them.
