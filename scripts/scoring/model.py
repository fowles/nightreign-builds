"""Effect model shared by every build: point scale, Pct effects, effect families."""
import re

POINTS_PER_PCT = 0.4  # per 1% of total damage or of effective HP (CLAUDE.md)
RALLY = "Partial HP Restoration upon Post-Damage Attacks"  # non-negotiable for melee (CLAUDE.md)
CATEGORIES = ("damage", "sustain", "utility", "penalties")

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
