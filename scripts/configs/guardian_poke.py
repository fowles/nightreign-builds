"""Guardian: halberd poke (Initial Standard Attack stack). From the original scripts/guardian_poke.py.

Single pokes that open a chain carry the damage, so Improved Initial Standard
Attack (ISA) copies stack on them. The normal side is fixed (`--base`); every
deep triple from the shortlist is scored with it.
"""
from configs.guardian_sustain import Config as GuardianSustain
from scoring import load_relics
from scoring.search import seat

ISA = "Improved Initial Standard Attack"
BASE = ("R01922", "R00156", "R01208")
COVERAGE = {
    "all": 1.0,  # halberd hits, skills, counters: effectively all physical
    "initial": 0.5,  # guess: single pokes that open a chain; the main damage source
    "guard_counter": 0.15,  # guess: still taken on big openings
    "skill": 0.05,  # guess: Whirlwind is used for its negation buff, not its damage
    "crit": 0.03,  # guess: ripostes/backstabs are rare from guard
}


def isa_copies(relics):
    return sum(1 for r in relics for fam, _, _ in r.parsed if fam == ISA)


class Config(GuardianSustain):
    PARAMS = {"min_isa": 0, "initial": COVERAGE["initial"], "base": ",".join(BASE)}
    PARAM_ARGS = {
        "min_isa": {"help": "minimum ISA copies across all six slots"},
        "initial": {"help": "share of damage from chain-opening pokes"},
        "base": {"help": "the three relics fixed in the normal slots"},
    }
    search_defaults = {"per_slot": 60}
    stacking = GuardianSustain.stacking | {ISA}

    def __init__(self, **params):
        super().__init__(**params)
        # Quirk kept from the original: --initial changes the damage share after the
        # weights were built, so relic ranking keeps the default share (CLAUDE_TODO.md).
        self.coverage = {**self.coverage, "initial": self.params["initial"]}
        self._slices = None

    def damage_table(self):
        # The shared families keep their ranks from the sustain build's coverage.
        self.coverage = GuardianSustain.coverage
        table = GuardianSustain.damage_table(self)
        self.coverage = COVERAGE
        pct = self.pct
        table.update({
            ISA: pct([15], "initial"),  # wiki.gg; copies stack (confirmed by you). Game8 says ~12-13%
            "Improved Guard Counters": pct([23, 25, 29], "guard_counter"),  # rescoped to the smaller share
            "Guard counter is given a boost based on current HP": pct([18], "guard_counter"),  # guess
            "Improved Skill Attack Power": pct([15], "skill"),
            "Improved Critical Hits": pct([18, 23], "crit"),
        })
        return table

    def sustain_table(self):
        table = GuardianSustain.sustain_table(self)
        # Pokes into attacking enemies are thrust counters: 15 hits x 2.5% / 3.3% (hit count guessed)
        table["HP Restoration upon Thrusting Counterattack"] = self.heal([0.375, 0.495])
        return table

    def requirements(self):
        reqs = {"rally": self.has_rally}
        if self.params["min_isa"]:
            reqs[f"{self.params['min_isa']}+ ISA"] = lambda rs: isa_copies(rs) >= self.params["min_isa"]
        return reqs

    def search_opts(self, args, relics, normal, deep):
        opts = super().search_opts(args, relics, normal, deep)
        by_id = {r.id: r for r in load_relics()}
        fixed = seat([by_id[i] for i in self.params["base"].split(",")], normal)
        if fixed is None:
            return None
        opts.fixed_normal = fixed
        # Every shortlisted deep triple is crossed (no per-side cut); ISA and rally
        # relics are always candidates.
        opts.keep = 10**9
        opts.bucket = lambda combo: 0
        opts.buckets = 1
        opts.always = lambda r: isa_copies([r]) > 0 or self.has_rally([r])
        opts.require_all = tuple(self.requirements().values())
        return opts

    def summary_flags(self, relics):
        return f"ISA {isa_copies(relics)}"
