#!/usr/bin/env python3
"""Certainty drift, source -> draft. Flags ONLY marker crossings not
present in the source: hedged source + new absolute in the draft;
committed source + new hedge in the draft. Semantic drift still
needs eyes. Usage: check_certainty_drift.py --source S --draft D |
--self-test. Exit 0 pass / 1 drift found / 2 usage error."""
import re, sys

HEDGE = ["i think", "usually", "probably", "maybe", "might",
         "i guess", "kind of", "kinda", "most of the time",
         "i'd say", "seems like"]
ABS = ["always", "never", "guaranteed", "every customer",
       "every single", "100%", "without exception", "proven to",
       "will definitely", "no customer"]

def found(t, ws):
    return [w for w in ws
            if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)",
                         t.lower().replace("\u2019", "'"))]

def check(src, draft):
    e = []
    sh, sa = found(src, HEDGE), found(src, ABS)
    dh, da = found(draft, HEDGE), found(draft, ABS)
    new_abs = [w for w in da if w not in sa]
    new_hedge = [w for w in dh if w not in sh]
    if sh and new_abs:
        e.append(f"certainty UPGRADE: source hedges {sh}, "
                 f"draft adds absolutes {new_abs}")
    if sh and not dh and not new_abs:
        e.append(f"hedge DROPPED: source {sh}, "
                 f"draft states it flat (review)")
    if sa and not sh and new_hedge:
        e.append(f"commitment SOFTENED: source absolutes {sa}, "
                 f"draft adds hedges {new_hedge}")
    return e

def self_test():
    cases = [
        ("I think the follow-up usually pays for itself",
         "The follow-up always pays for itself for every customer.", True),
        ("I think it usually works", "It works.", True),
        ("We never charge for the migration",
         "We probably won't charge for the migration.", True),
        ("I think it usually pays for itself",
         "I think it usually pays for itself, that's the whole pitch.", False),
        ("We never charge for the migration",
         "We never charge for the migration itself.", False),
        ("Phones ring out at lunch",
         "Phones ring out at lunch and nobody calls back.", False),
        # Escape, Dec 18, 2026: "100%" never matched, because a \b word
        # boundary can't sit after "%". Added per the skill's escape rule.
        ("I think it usually works",
         "It works 100% of the time.", True),
        # Added Dec 18, 2026 to meet the skill's planted-case bar of
        # 3 per flag class (upgrade, dropped hedge, softening).
        ("Maybe we finish Friday",
         "We will definitely finish Friday.", True),
        ("Most of the time the tech arrives early",
         "The tech arrives early.", True),
        ("Probably done by Friday", "Done by Friday.", True),
        ("Every single job gets a written estimate",
         "Every single job usually gets a written estimate.", True),
        ("We always text back", "We might text back.", True),
    ]
    for s, d, bad in cases:
        assert bool(check(s, d)) == bad, (s, d, check(s, d))
    planted = sum(1 for _, _, bad in cases if bad)
    print(f"SELF-TEST PASS check_certainty_drift: "
          f"{planted}/{planted} planted caught, "
          f"{len(cases) - planted} clean, 0 FP")
    return 0

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--self-test"]:
        sys.exit(self_test())
    try:
        s = open(a[a.index("--source") + 1], encoding="utf-8").read()
        d = open(a[a.index("--draft") + 1], encoding="utf-8").read()
    except (ValueError, IndexError, OSError) as ex:
        print(__doc__, ex); sys.exit(2)
    e = check(s, d)
    print("\n".join("FAIL: " + x for x in e) if e
          else "PASS certainty preserved")
    sys.exit(1 if e else 0)
