"""Effect model shared by every build: point scale, Pct effects, effect families."""
import re

POINTS_PER_PCT = 0.4  # per 1% of total damage or of effective HP (CLAUDE.md)
RALLY = "Partial HP Restoration upon Post-Damage Attacks"  # non-negotiable for melee (CLAUDE.md)
# Rally +1 and +2 stack with each other (base does not); their heal multipliers
# (1.25x, 1.35x the base) multiply, so the pair heals w1 * w2 / w0 (CLAUDE.md).
RALLY_PAIR = (1, 2)
CATEGORIES = ("damage", "sustain", "utility", "penalties")
# Defensive families whose copies stack (multiply), per the data tool's SelfStacking = 1
# (reference/stacking-data.md). Other non-attack families count their best copy only.
DEFENSE_STACKING = frozenset({
    *(f"{e} Damage Negation Up" for e in ("Fire", "Holy", "Lightning", "Magic")),
    *(f"Improved {e} Damage Negation" for e in ("Fire", "Holy", "Lightning", "Magic", "Physical", "Affinity")),
    "Improved Damage Negation at Low HP",
    "Increased Maximum HP",
    "Poise",
})

TIER_RE = re.compile(r"^(.*?) \+(\d+)$")
DORMANT_RE = re.compile(r"^Dormant Power Helps Discover (.+)$")
START_RE = re.compile(r"^Starting armament (?:inflicts (.+)|deals (.+) damage)$")


class Pct(float):
    """A percentage effect that combines multiplicatively in Build.breakdown().

    kind: "damage", "maxhp", "heal" (size = max-HP bars per fight), "negation" or "fp".
    scope: damage slice tag, negation type, or "self".
    Its float value is a linear single-effect weight, used to rank relics for search.
    """

    def __new__(cls, rank, kind, scope, size):
        obj = super().__new__(cls, rank)
        obj.kind, obj.scope, obj.size = kind, scope, size
        return obj


def family(text):
    """(family, tier): an effect's text with any trailing " +N" split off."""
    m = TIER_RE.match(text)
    return (m.group(1), int(m.group(2))) if m else (text, 0)
