"""Undertaker Deep of Night loadout search: successive-attack light chains, survivability first.

Usage: uv run scripts/undertaker_successive.py [--weapon hammer|dual|twinblade|curved|fist]
       [--top N] [--vessel NAME] [--max-curses N] [--no-necklace]

Build: Undertaker keeps light-attack chains going inside Trance (30% negation,
hyperarmor), so the chain-finisher buff and Glass Necklace's
`Successive Attacks Boost Attack Power` stay up. Rally pays back every hit Trance
tanks. Loathsome Hex closes gaps, triggers the Art attack buff, and with the deep
`Executing Art readies Character Skill` she goes straight back into Trance.
Glass Necklace (R01931, Green, the only relic with Successive Attacks) is locked
into a normal slot unless --no-necklace. Weapon-drop variants (twinblade, curved,
fist) must carry a Dormant Power for their weapon.

Weapon variants (--weapon):
  hammer     one hammer, two-handed or with a seal (Undertaker's Hammer, Marika's Hammer)
  dual       power-stanced hammers (two light-chain hammers)
  twinblade  a Str/Dex twinblade drop, with the [Undertaker] Dex swap
  curved     a curved sword drop (paired or single). Every loadout must carry the
             [Undertaker] Dex swap: at base Dex 13 a curved sword isn't worth wielding
  fist       paired fists from a drop (Caestus, Spiked Caestus, Katar...), no Dex swap

Reuses the scoring engine in scripts/raider_charged.py (damage and sustain
products, curses, stacking). This script replaces its coverage, weights, curse,
Dormant Power and vessel tables before any relic is scored.
"""
import argparse
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
import buildfile  # noqa: E402
import raider_charged as rc  # noqa: E402

NECKLACE = "R01931"  # Glass Necklace
DEX_SWAP = "[Undertaker] Improved Dexterity, Reduced Vigor and Faith"
MIND_SWAP = "[Undertaker] Improved Mind and Faith, Reduced Strength"
CHAIN = "[Undertaker] Attack power increased by landing the final blow of a chain attack"
ART_BUFF = "[Undertaker] Activating Ultimate Art increases attack power"
HEX_TRANCE = "[Undertaker] Executing Art readies Character Skill"

# Per weapon: the weapon-class scope's coverage, plus class-specific families.
# Coverage = share of total damage dealt with that class across runs (guesses).
WEAPONS = {
    "hammer": dict(scope=0.7, cls="Hammer", plural="Hammers", three=0.15, two_hand=2, two_arm=1, dex_swap=None),
    "dual": dict(scope=0.7, cls="Hammer", plural="Hammers", three=0.3, two_hand=0.5, two_arm=3, dex_swap=None),
    # Blade classes need a drop and a Dex swap; the starting hammer covers the early run.
    "twinblade": dict(scope=0.5, cls="Twinblade", plural="Twinblades", three=0.1, two_hand=2, two_arm=0.5, dex_swap=12),
    # Curved swords lean on Dex (Scimitar, Shamshir, Bandit's Curved Sword), so Dex
    # 13 -> 32 gains more than on a Str/Dex twinblade: guessed +20% AR (unverified).
    # The swap is required: without it the class isn't worth picking up.
    "curved": dict(scope=0.5, cls="Curved Sword", plural="Curved Swords", three=0.2, two_hand=0.5, two_arm=2, dex_swap=20, require_dex=True),
    # Fists come paired and chain fast. Str/Dex scaling, so no stat swap needed.
    "fist": dict(scope=0.5, cls="Fist", plural="Fists", three=0.25, two_hand=0.5, two_arm=3, dex_swap=None, drop=True),
}


def configure(weapon):
    w = WEAPONS[weapon]
    blade = w["dex_swap"] is not None
    drop = w.get("drop", blade)  # main weapon needs a drop; the starting hammer covers the early run
    cls, plural = w["cls"], w["plural"]
    rc.COVERAGE.clear()
    rc.COVERAGE.update({
        "all": 1.0,  # everything is physical: hammer chains, Hex
        "weapon": w["scope"],
        # Starting hammer before a blade drops (blade variants only).
        "hammer": 0.2 if drop else 0.0,
        "initial": 0.12,  # first hit of each light chain: ~1/5 of chain damage x ~0.6 of damage from light chains
        "skill": 0.05,  # weapon skill (Prayerful Strike heals; small damage share)
        "crit": 0.04,  # stance-break crits; Trance chains break stance well
    })
    damage = {
        "Physical Attack Up": rc.pct([4, 5, 6, 10.5, 12]),  # wiki.gg, post-1.03
        "Attack power increased for each Night Invader defeated": rc.pct([20]),  # meta anchor
        "Attack power increased for each evergaol prisoner defeated": rc.pct([5]),  # guess
        "Improved Melee Attack Power": rc.pct([5]),  # wiki.gg (Will of the Balancers)
        # +12% for 20 s after a chain finisher (wiki.gg, post-1.03.2 buff). The
        # build lives in light chains, so uptime ~0.8. Copies assumed not to stack (unverified).
        CHAIN: rc.pct([9.6]),
        # +14% for 40 s after Hex (wiki.gg). Hex roughly every 80 s with Auto Charge
        # and Confluence: uptime ~0.5. Copies assumed not to stack (unverified).
        ART_BUFF: rc.pct([7]),
        # Glass Necklace: +5% ramping to +6.5% then +9% (wiki.gg, possibly pre-1.03.2
        # nerf). Average ~6% while chaining (unverified).
        "Successive Attacks Boost Attack Power": rc.pct([6]),
        f"Improved {cls} Attack Power": rc.pct([10], "weapon"),  # size guessed
        f"Improved Attack Power with 3+ {plural} Equipped": rc.pct([10 * w["three"]], "weapon"),  # ~10% x availability
        "Improved Skill Attack Power": rc.pct([15], "skill"),  # wiki.gg; weapon skill only
        "Improved Critical Hits": rc.pct([18, 23], "crit"),  # +1 = 23% per wiki.gg; base guessed
        "Improved Initial Standard Attack": rc.pct([15], "initial"),  # wiki.gg
        "Taking attacks improves attack power": rc.pct([4]),  # guess: Trance tanks hits on purpose
        "Physical attack power increases after using grease items": rc.pct([1.5]),  # needs grease; low uptime
        # Conditional status buffs need a status weapon or teammate; highest tier only.
        "Attack power up when facing frostbite-afflicted enemy": rc.pct([1, 1.5, 2]),
        "Attack power up when facing poison-afflicted enemy": rc.pct([1, 1.5, 2]),
        "Attack power up when facing scarlet rot-afflicted enemy": rc.pct([1, 1.5, 2]),
        "Strength": [0, 1.5, 2, 3],  # guess; Str A
        "Faith": [0, 1, 1.5, 2],  # guess; Faith A, Marika's Hammer
        "Dexterity": [0, 1, 1.5, 2] if blade else [0, 0.5, 0.8, 1] if drop else [0, 0, 0, 0],
        "Improved Stance-Breaking when Two-Handing": [w["two_hand"]],  # hand-weighted
        "Improved Stance-Breaking when Wielding Two Armaments": [w["two_arm"]],  # hand-weighted
        MIND_SWAP: [-8],  # Str -15 on a Str A build
        "[Revenant] Improved Strength, Reduced Faith": [0],  # tagged for Revenant: wasted
    }
    if blade:
        # Dex +19 on a Str/Dex blade: guessed +12% AR on blade hits. Its Vigor and
        # Faith costs are scored in penalties (see stat_cost()).
        damage[DEX_SWAP] = rc.pct([w["dex_swap"]], "weapon")
    if drop:
        damage["Improved Hammer Attack Power"] = rc.pct([10], "hammer")
    sustain = {
        # Rally: meta anchor, non-negotiable for melee. Trance eats a hit, the next
        # chain heals it back.
        "Partial HP Restoration upon Post-Damage Attacks": rc.heal([1.5, 1.875, 2.025]),
        f"HP Restoration upon {cls} Attacks": rc.heal([0.25 * w["scope"] / 0.7]),  # guess: light chains proc often
        "Continuous HP Recovery": rc.heal([0.25]),  # guess
        "Slowly restore HP for self and nearby allies when HP is low": rc.heal([0.25]),  # guess
        "Improved Flask HP Restoration": rc.heal([0.1]),
        "HP restored when using medicinal boluses, etc.": rc.heal([0.03, 0.05]),
        "Increased Maximum HP": rc.ehp([10]),  # guess: size unsourced
        "Max HP increased for each great enemy defeated at a Great Church.": rc.ehp([2.5]),
        "Vigor": rc.ehp([0, 2, 3.5, 5]),  # guess: % max HP per relic tier
        "Improved Physical Damage Negation": rc.negation([8, 10.5, 12], "physical"),  # base guessed
        "Improved Affinity Damage Negation": rc.negation([6, 10.5, 12], "affinity"),
        "Improved Damage Negation at Low HP": rc.ehp([3]),  # guess
        "Fire Damage Negation Up": rc.negation([10], "fire"),
        "Improved Fire Damage Negation": rc.negation([10, 15, 16], "fire"),
        "Holy Damage Negation Up": rc.negation([10], "holy"),
        "Improved Holy Damage Negation": rc.negation([10, 15, 16], "holy"),
        "Lightning Damage Negation Up": rc.negation([10], "lightning"),
        "Improved Lightning Damage Negation": rc.negation([10, 15, 16], "lightning"),
        "Magic Damage Negation Up": rc.negation([10], "magic"),
        "Improved Magic Damage Negation": rc.negation([10, 15, 16], "magic"),
        # One extra Trance (8 s of 30% negation + hyperarmor) per Hex, ~every 80 s:
        # ~+0.1 Trance uptime x 30% = ~3% negation of everything. Its +10% damage
        # piece (~1%) is folded in here, not scored as damage.
        HEX_TRANCE: rc.negation([4], "all"),
        "Poise": [0, 1, 1.5, 2],  # hand-weighted: Trance already gives hyperarmor
        "Improved Poise & Damage Negation When Knocked Back by Damage": [1.5],  # hand-weighted
        # Team
        "Flask Also Heals Allies": rc.team([10]),  # guess
        "Defeating enemies restores HP for allies but not for self": rc.team([2.5]),  # guess
        # Hex heals allies it passes through (30% max HP + 100); hitting them on the
        # way to a boss is occasional (guess).
        "[Undertaker] Contact with allies restores their HP while Ultimate Art is activated": rc.team([3]),
    }
    if drop:
        sustain["HP Restoration upon Hammer Attacks"] = rc.heal([0.07])  # early run only
    utility = {
        # All hand-weighted. Trance uptime is this build's defense, so cooldown is worth more than usual.
        "Character Skill Cooldown Reduction": [0, 3, 4.5, 6],
        "Ultimate Art Auto Charge": [0, 2, 3, 4],  # Hex drives the Art buff and Hex -> Trance
        "Defeating enemies fills more of the Art gauge": [2, 3],
        "Critical hits fill more of the Art gauge": [1, 1.5],
        "FP Restoration upon Successive Attacks": [1],
        f"FP Restoration upon {cls} Attacks": [1],  # weapon skill FP (Prayerful Strike)
        "Reduced FP Consumption": [0.5],
        "Increased Maximum FP": [0.3],
        "Items confer effect to all nearby allies": [0.5],
    }
    rc.CATEGORIES.clear()
    rc.CATEGORIES.update(damage=damage, sustain=sustain, utility=utility)
    rc.WEIGHTS = {fam: v for fams in rc.CATEGORIES.values() for fam, v in fams.items()}
    rc.CATEGORY = {fam: cat for cat, fams in rc.CATEGORIES.items() for fam in fams}
    rc.STACKING.clear()
    rc.STACKING |= {
        "Physical Attack Up",
        "Improved Melee Attack Power",
        f"Improved {cls} Attack Power",
        f"Improved Attack Power with 3+ {plural} Equipped",
        "Improved Hammer Attack Power",
        "Improved Skill Attack Power",
        "Improved Initial Standard Attack",
    }
    # Starting armament conversions turn the physical starting hammer elemental.
    rc.PREFIX_WEIGHTS = [
        ("Starting armament deals", -0.3 if drop else -1, "damage"),
        ("Starting armament inflicts", 0.2 if drop else 0.5, "damage"),
        ("Changes compatible armament's incantation", 0, "utility"),
    ]
    # Drop variants must carry their own weapon's Dormant Power (see main), so it
    # scores neutral; a Hammers one would dilute it.
    rc.DORMANT_OK = {plural: 0, "Hammers": -1} if drop else {"Hammers": 0}
    rc.CURSE_PENALTY.clear()
    rc.CURSE_PENALTY.update({
        "Taking Damage Causes Death Buildup": rc.DISQUALIFY,  # frontline tank in Trance
        "Taking Damage Causes Sleep Buildup": rc.DISQUALIFY,
        "Taking Damage Causes Poison Buildup": -6,
        "Taking Damage Causes Rot Buildup": -6,
        "Taking Damage Causes Frost Buildup": -6,
        "Taking Damage Causes Blood Loss Buildup": -6,
        "Taking Damage Causes Madness Buildup": -6,
        "Ultimate Art Charging Impaired": -10,  # Art buff and Hex -> Trance both ride on Hex
        "Reduced Intelligence and Dexterity": -3 if blade else -1 if drop else -0.5,
        "Reduced Dexterity and Faith": -4 if blade else -2.5,
        "Reduced Strength and Intelligence": -2.5 if blade else -5,  # Str A
        "Reduced Faith and Strength": -3 if blade else -5,
        "Reduced Rune Acquisition": -1,
        "Repeated Evasions Lower Damage Negation": -0.5,  # Trance dashes, she mostly tanks
        "Reduced Damage Negation After Evading": -10,  # very bad (CLAUDE.md)
        "Reduced Damage Negation for Flask Usages": -2.5,
        "Reduced Flask HP Restoration": -3,
        "Near Death Reduces Max HP": -3,
        "All Resistances Down": -3,
        "Lower Attack When Below Max HP": -5,
        "Poison Buildup When Below Max HP": -4,
        "Rot Buildup When Below Max HP": -4,
        "Reduced Vigor and Arcane": 0,  # scored through CURSE_MAXHP; Arcane is free
        "Continuous HP Loss": -4,
    })
    rc.CURSE_MAXHP = {"Reduced Vigor and Arcane": -5}  # guess: mirrors Vigor +3
    global STAT_COST
    # Dex swap costs Vigor -5 (~-4% max HP = -1.6) and Faith -13 (~-4% damage on a
    # Faith A kit = -1.6; more on Marika's Hammer). Guesses.
    STAT_COST = -3.2


STAT_COST = 0.0
# Loadout requirements for the weapon variant: predicates over a relic list. Every
# loadout must meet all of them. During search each met requirement adds
# REQUIRE_BONUS, which keeps qualifying relics through the per-slot and triple
# cuts; results are rescored without it.
REQUIRES = []
REQUIRE_BONUS = 0.0
_breakdown = rc.breakdown


def breakdown(relics):
    """rc.breakdown plus the Dex swap's stat costs (as a penalty) and the search bonus."""
    parts = _breakdown(relics)
    if any(DEX_SWAP in r.cats for r in relics):
        parts["penalties"] += STAT_COST
    parts["penalties"] += REQUIRE_BONUS * sum(req(relics) for req in REQUIRES)
    return parts


rc.breakdown = breakdown  # rc.score and rc.describe look it up at call time


VESSELS = {
    "Undertaker's Urn": ("BGG", "BGG"),
    "Undertaker's Goblet": ("RYY", "RYY"),
    "Undertaker's Chalice": ("GYW", "BGY"),
    "Soot-Covered Undertaker's Urn": ("RRB", "RRB"),
    "Sealed Undertaker's Urn": ("GBB", "YRR"),  # normal colors unverified (wiki.gg)
    "Sealed Undertaker's Urn (Fextralife colors)": ("GGB", "YRR"),
    "Decrepit Undertaker's Goblet": ("RBB", "RBB"),  # normal colors unverified
    "Forgotten Undertaker's Goblet": ("YYR", "BYW"),  # unverified
    "Sacred Erdtree Grail": ("YYY", "YYY"),
    "Spirit Shelter Grail": ("GGG", "GGG"),
    "Giant's Cradle Grail": ("BBB", "BBB"),
    "Scadutree Grail": ("RRR", "RRR"),
}


def has(relics, fam):
    return any(fam in r.fams or any(f == fam for f, _ in r.stack) for r in relics)


def normal_with(pool, colors, locked, per_slot, keep):
    """Best normal triples that contain `locked`, in every slot it fits."""
    out, seen = [], set()
    for i, c in enumerate(colors):
        if not locked.fits(c):
            continue
        rest = [cc for j, cc in enumerate(colors) if j != i]
        cands = [sorted((r for r in pool if r.fits(cc) and r is not locked), key=lambda r: -r.solo)[:per_slot] for cc in rest]
        for a, b in itertools.product(*cands):
            if a is b:
                continue
            combo = [a, b]
            combo.insert(i, locked)
            key = frozenset(r.id for r in combo)
            if key in seen:
                continue
            seen.add(key)
            out.append((rc.score(combo), tuple(combo)))
    out.sort(key=lambda t: -t[0])
    with_rally = [t for t in out if has(t[1], rc.RALLY)]
    without = [t for t in out if not has(t[1], rc.RALLY)]
    return with_rally[: keep // 2] + without[: keep // 2]


def search(relics, normal, deep, per_slot, keep, max_curses, lock):
    std = [r for r in relics if r.kind == "standard" and r.solo > rc.DISQUALIFY / 2]
    dp = [r for r in relics if r.kind == "deep" and r.solo > rc.DISQUALIFY / 2]
    if lock:
        necklace = next(r for r in std if r.id == NECKLACE)
        nt = normal_with(std, normal, necklace, per_slot, keep)
    else:
        nt = rc.top_triples(std, normal, per_slot, keep, max_curses)
    dt = rc.top_triples(dp, deep, per_slot, keep, max_curses)
    results = []
    for _, n in nt:
        for _, d in dt:
            if rc.curse_count(n + d) <= max_curses:
                results.append((rc.score(n + d), n, d))
    results = [t for t in results if has(t[1] + t[2], rc.RALLY)]  # rally is non-negotiable for melee
    if REQUIRES:
        full = REQUIRE_BONUS * len(REQUIRES)
        results = [(t - full, n, d) for t, n, d in results if all(req(n + d) for req in REQUIRES)]
    results.sort(key=lambda t: -t[0])
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weapon", choices=WEAPONS, default="hammer")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--vessel")
    ap.add_argument("--per-slot", type=int, default=60)
    ap.add_argument("--keep", type=int, default=1500)
    ap.add_argument("--max-curses", type=int, default=99, help="cap on total curses per loadout")
    ap.add_argument("--no-necklace", action="store_true", help="don't lock Glass Necklace in")
    buildfile.add_args(ap)
    args = ap.parse_args()
    configure(args.weapon)
    rc.VESSELS.clear()
    rc.VESSELS.update(VESSELS)
    global REQUIRE_BONUS
    w = WEAPONS[args.weapon]
    REQUIRES.clear()
    if w.get("drop", w["dex_swap"] is not None):
        # A weapon-drop variant must carry its own weapon's Dormant Power.
        REQUIRES.append(lambda rs, p=w["plural"]: any(p in r.dormant for r in rs))
    if w.get("require_dex"):
        REQUIRES.append(lambda rs: any(DEX_SWAP in r.cats for r in rs))
    REQUIRE_BONUS = 100.0 if REQUIRES else 0.0
    relics = rc.load()  # relic solo scores include the bonus, so qualifying relics rank first
    bonus, REQUIRE_BONUS = REQUIRE_BONUS, 0.0
    true_solo = {r.id: rc.score([r]) for r in relics}  # for display
    search_solo = {r.id: r.solo for r in relics}
    REQUIRE_BONUS = bonus
    lock = not args.no_necklace
    summary = []
    out = buildfile.Collector(args, "Undertaker")
    for name, (normal, deep) in VESSELS.items():
        if args.vessel and args.vessel != name:
            continue
        if lock and not any(c in "GW" for c in normal):
            continue  # no normal slot for Glass Necklace (Green)
        res = search(relics, normal, deep, args.per_slot, args.keep, args.max_curses, lock)
        if not res:
            print(f"--- {name}: no loadout meets the requirements")
            continue
        bonus, REQUIRE_BONUS = REQUIRE_BONUS, 0.0  # describe() and the summary show true scores
        for r in relics:
            r.solo = true_solo[r.id]
        best = res[0][1] + res[0][2]
        out.add(name, normal, deep, res, rc.breakdown)
        summary.append((res[0][0], name, rc.breakdown(best)))
        print(f"=== {name}  normal {normal} / deep {deep}")
        for total, n, d in res[: args.top]:
            print(rc.describe(total, n, d, normal, deep))
        print()
        REQUIRE_BONUS = bonus
        for r in relics:
            r.solo = search_solo[r.id]
    print(f"=== summary ({args.weapon})")
    for s, name, parts in sorted(summary, key=lambda t: -t[0]):
        print(f"  {s:6.1f}  {name:32}  {rc.format_parts(parts)}")

    out.write()

if __name__ == "__main__":
    # The search now runs on the shared engine (scripts/scoring, scripts/configs/undertaker_successive.py).
    # The code above stays until the parity tests that compare against it are retired.
    from scoring.cli import run

    run("undertaker_successive")
