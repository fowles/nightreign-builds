"""Score loadouts with a legacy scoring script, set up the way its main() does.

Usage: uv run tests/legacy_score.py <script> [script args...] < {"loadouts": [[id, ...], ...]}
Prints a JSON list of {damage, sustain, utility, penalties} per loadout.

Each run is its own process because the legacy scripts patch shared module
globals (raider_charged is monkeypatched by four other scripts). Delete this
file once every legacy engine is retired (plan Task 7).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))


def parse(mod, argv):
    """Parse argv with the legacy script's own parser, without running main()."""
    captured = {}

    class Stop(Exception):
        pass

    real = argparse.ArgumentParser.parse_args

    def grab(self, args=None, namespace=None):
        captured["args"] = real(self, argv, namespace)
        raise Stop

    argparse.ArgumentParser.parse_args = grab
    try:
        mod.main()
    except Stop:
        pass
    finally:
        argparse.ArgumentParser.parse_args = real
    return captured["args"]


def setup_raider_charged(argv):
    import raider_charged as rc
    parse(rc, argv)
    relics = rc.load()
    return relics, rc.breakdown


def setup_duchess_twinblade(argv):
    import duchess_twinblade as m
    import raider_charged as rc
    args = parse(m, argv)
    rc.CATEGORIES["damage"] = m.damage_table(args.twinblade)
    rc.WEIGHTS = {fam: w for fams in rc.CATEGORIES.values() for fam, w in fams.items()}
    rc.CATEGORY = {fam: cat for cat, fams in rc.CATEGORIES.items() for fam in fams}
    return rc.load(), rc.breakdown


def setup_wylder_skill(argv):
    import raider_charged as rc
    import wylder_skill as m
    args = parse(m, argv)
    m.tune(args.skill_share, args.bleed)
    return rc.load(), rc.breakdown


def setup_raider_fists(argv):
    import raider_charged as rc
    import raider_fists as m
    parse(m, argv)
    return rc.load(), m.breakdown


def setup_undertaker_successive(argv):
    import raider_charged as rc
    import undertaker_successive as m
    args = parse(m, argv)
    m.configure(args.weapon)
    return rc.load(), rc.breakdown  # patched to m.breakdown; REQUIRE_BONUS stays 0


def setup_guardian_sustain(argv):
    import guardian_sustain as gs
    parse(gs, argv)
    return gs.load(), gs.breakdown


def setup_guardian_poke(argv):
    import guardian_poke as m
    import guardian_sustain as gs
    args = parse(m, argv)
    gs.COVERAGE["initial"] = args.initial
    return gs.load(), gs.breakdown


def setup_executor_sleep(argv):
    import executor_sleep as m
    parse(m, argv)
    return m.load(), m.breakdown


def setup_raider_dregs(argv):
    import raider_dregs as m
    parse(m, argv)
    return m.load(), m.breakdown


def setup_ironeye(argv):
    import ironeye as m
    args = parse(m, argv)
    model = m.Model(args.build, args.switch_add)
    return m.load(model), lambda rs: m.breakdown(rs, model)


def setup_revenant_incant(argv):
    import revenant_incant as m
    args = parse(m, argv)
    model = m.Model(args.build, args.rally)
    return m.load(model), lambda rs: m.breakdown(rs, model)


SETUP = {
    "raider_charged": setup_raider_charged,
    "duchess_twinblade": setup_duchess_twinblade,
    "wylder_skill": setup_wylder_skill,
    "raider_fists": setup_raider_fists,
    "undertaker_successive": setup_undertaker_successive,
    "guardian_sustain": setup_guardian_sustain,
    "guardian_poke": setup_guardian_poke,
    "executor_sleep": setup_executor_sleep,
    "raider_dregs": setup_raider_dregs,
    "ironeye": setup_ironeye,
    "revenant_incant": setup_revenant_incant,
}


def main():
    script, argv = sys.argv[1], sys.argv[2:]
    relics, breakdown = SETUP[script](argv)
    by_id = {r.id: r for r in relics}
    req = json.load(sys.stdin)
    out = []
    for ids in req["loadouts"]:
        parts = breakdown([by_id[i] for i in ids])
        out.append({k: float(v) for k, v in parts.items()})
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
