"""Shared curse penalties: one table for every build, split only by melee vs. ranged.

A config's `curse_penalty` holds just what depends on the build: stat curses
(its scaling), and curses it uses as an engine (executor sleep, raider dregs).
Any curse it lists replaces the shared rule below. Everything else comes from here.

Sizes (Fextralife depth-relic table, Steam players): Art gauge gain x0.85,
+45% damage taken right after a dodge, All Resistances Down -80 to every
resistance, runes x0.9, Continuous HP Loss ~2 HP/s (player-reported).
"""
DISQUALIFY = -1000

ARD = "All Resistances Down"
RUNES = "Reduced Rune Acquisition"
HP_LOSS = "Continuous HP Loss"

ON_HIT_LETHAL = ("Death", "Sleep", "Madness")  # a proc takes you out of the fight
ON_HIT_DOT = ("Poison", "Rot")
ON_HIT_BURST = ("Blood Loss", "Frost")

# curse -> (melee, ranged) points per copy. Ranged builds take far fewer hits.
SPLIT = {
    **{f"Taking Damage Causes {a} Buildup": (DISQUALIFY, -1.5) for a in ON_HIT_LETHAL},
    **{f"Taking Damage Causes {a} Buildup": (-6, -1.5) for a in ON_HIT_DOT},
    **{f"Taking Damage Causes {a} Buildup": (-8, -1.5) for a in ON_HIT_BURST},  # burst / damage-taken debuff: worse up close
    "Poison Buildup When Below Max HP": (-4, -1),
    "Rot Buildup When Below Max HP": (-4, -1),
    "Lower Attack When Below Max HP": (-5, -1),  # -8.5% below 85% HP; melee lives there
}

# curse -> points per copy, every build.
FLAT = {
    "Ultimate Art Charging Impaired": -3,  # -15% Art gauge gain: avoided, not a dealbreaker
    "Reduced Damage Negation After Evading": DISQUALIFY,  # +45% damage on a dodge that fails
    "Reduced Damage Negation for Flask Usages": -2.5,
    "Reduced Flask HP Restoration": -3,
}

ARD_BASE = -3  # one copy is moderate; each further copy doubles the total (-3, -9, -21)
HP_LOSS_RAW = -12  # debilitating: a constant drain through the whole run
HP_LOSS_OFFSET = -2  # with a continuous HP recovery effect on the loadout
# Continuous HP recovery effects that cancel the drain. Configs add their own (Build.hp_regen).
HP_REGEN = frozenset({
    "Continuous HP Recovery",
    "[Executor] Slowly Restore HP upon Ability Activation",
})


def runes(n):
    """One copy is minor; they accelerate: -1, -6, -15."""
    return -(2 * n * n - n)


def ard(n):
    return ARD_BASE * (2 ** n - 1)


def shared_penalty(curse, n, ranged, regen):
    """Points for `n` copies of `curse` under the shared rules; None if no rule covers it.

    `regen` says whether the loadout carries a continuous HP recovery effect.
    """
    if curse in SPLIT:
        return SPLIT[curse][1 if ranged else 0] * n
    if curse in FLAT:
        return FLAT[curse] * n
    if curse == ARD:
        return ard(n)
    if curse == RUNES:
        return runes(n)
    if curse == HP_LOSS:
        return (HP_LOSS_OFFSET if regen else HP_LOSS_RAW) * n
    return None
