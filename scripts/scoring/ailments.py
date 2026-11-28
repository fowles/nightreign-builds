"""Self-inflicted ailment procs from `Taking Damage Causes X Buildup` and
`X Buildup When Below Max HP` curses, shared by builds that use them as an engine
(Executor's Tenacity/sleep, Raider's Dregs ramp). All constants are per build.
"""
import math
from dataclasses import dataclass, field

# curse -> (ailment, buildup per hit) (wiki.gg)
ON_HIT = {
    "Taking Damage Causes Sleep Buildup": ("sleep", 40),
    "Taking Damage Causes Poison Buildup": ("poison", 52),
    "Taking Damage Causes Rot Buildup": ("rot", 44),
    "Taking Damage Causes Blood Loss Buildup": ("blood", 44),
    "Taking Damage Causes Frost Buildup": ("frost", 44),
    "Taking Damage Causes Madness Buildup": ("madness", 40),
    "Taking Damage Causes Death Buildup": ("death", 32),
}
# curse -> (ailment, buildup per second at <= 85% HP) (wiki.gg)
BELOW_MAX = {
    "Poison Buildup When Below Max HP": ("poison", 2 / 0.22),
    "Rot Buildup When Below Max HP": ("rot", 2 / 0.24),
}
RESIST_FAMILY = {
    "sleep": "Improved Sleep Resistance",
    "poison": "Improved Poison Resistance",
    "rot": "Improved Rot Resistance",
    "blood": "Improved Blood Loss Resistance",
    "frost": "Improved Frost Resistance",
    "madness": "Improved Madness Resistance",
    "death": "Improved Death Blight Resistance",
}
RESIST_SIZES = [75, 110, 130]  # wiki.gg
ARD = "All Resistances Down"


@dataclass
class AilmentModel:
    fight_seconds: float = 150
    hits_taken: float = 25  # hits taken per fight
    below_uptime: float = 0.6  # share of the fight at 85% HP or lower
    base_resist: float = 300  # the character's resistance to each ailment, late run
    resist_down: float = 0  # resistance lost per All Resistances Down (0: not modeled)
    resist_floor: float | None = None  # resistance can't drop below this (None: no floor)
    proc_cycle: dict = field(default_factory=lambda: {"other": 20})  # s per proc + immunity, by ailment ("other" = default)
    natural_buildup: float = 0  # enemy-inflicted buildup per fight (0: not modeled)
    on_hit: dict = field(default_factory=lambda: dict(ON_HIT))
    below_max: dict = field(default_factory=lambda: dict(BELOW_MAX))

    def buildup(self, curses):
        """Self-inflicted buildup per fight, by ailment."""
        out = {}
        for c, n in curses.items():
            if c in self.on_hit:
                a, b = self.on_hit[c]
                out[a] = out.get(a, 0) + n * b * self.hits_taken
            elif c in self.below_max:
                a, rate = self.below_max[c]
                out[a] = out.get(a, 0) + n * rate * self.below_uptime * self.fight_seconds
        return out

    def resist(self, base, down):
        r = base - down
        return r if self.resist_floor is None else max(self.resist_floor, r)

    def procs(self, curses, tiers):
        """(buildup, procs per fight by ailment, natural procs per fight) for a loadout.

        `tiers` maps family -> best tier on the loadout (resistance relics).
        """
        down = self.resist_down * curses.get(ARD, 0)
        buildup = self.buildup(curses)
        procs = {}
        for a, b in buildup.items():
            tier = tiers.get(RESIST_FAMILY[a], -1)
            resist = self.resist(self.base_resist + (RESIST_SIZES[tier] if tier >= 0 else 0), down)
            cycle = self.proc_cycle.get(a, self.proc_cycle["other"])
            procs[a] = min(b / resist, self.fight_seconds / cycle)
        natural = self.natural_buildup / self.resist(self.base_resist, down) if self.natural_buildup else 0.0
        return buildup, procs, natural

    def uptime(self, procs, seconds=20):
        """Share of the fight covered by a `seconds` buff triggered `procs` times at random."""
        return 1 - math.exp(-procs * seconds / self.fight_seconds)
