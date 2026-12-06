"""#1230 step 2: scores planted_fit_*.json against the pass rule of criteria_step2.md (rules 1-3), cell by cell.
  python3 score_planted.py planted_fit_v22v23_t21.json
Noise-limited cell: median loo_nbr / eps <= 10 (of that run kind). Families poly6, pole_far, asym; pole_near is reported only."""
import json
import sys

FAMS = ("poly6", "pole_far", "asym")
cells = list(json.load(open(sys.argv[1]))["cells"].values())
C = {(c["fam"], c["eps"], c["mutate"], c["cls"]): c for c in cells}
fail = {1: [], 2: [], 3: []}
valid = {"loo_rms": True, "loo_nbr": True, "spread": True}
print("cell                 NL(clean) p90/eps  | cover loo nbr spr (clean, mut) | NL(mut) interior flag(clean)")
for fam in FAMS:
    for eps in ("1e-24", "1e-20", "1e-16"):
        cl, mu = C[(fam, eps, False, "full")], C[(fam, eps, True, "full")]
        nl = cl["nbr_over_eps_p50"] <= 10
        if nl and cl["p90"] > 10:
            fail[1].append((fam, eps, f"p90 {cl['p90']:.3g} eps"))
        for k, key in (("loo_rms", "cover_loo"), ("loo_nbr", "cover_nbr"), ("spread", "cover_spread")):
            for c in (cl, mu):
                if c[key] < 0.9:
                    valid[k] = False
        nlm = mu["nbr_over_eps_p50"] <= 10
        r3 = ""
        if nlm:
            if mu["caught_interior"] < 0.9:
                fail[3].append((fam, eps, f"interior caught {mu['caught_interior']:.2f} < 0.90")); r3 += " INTERIOR-FAIL"
            if cl["flag_rate"] > 0.10:
                fail[3].append((fam, eps, f"unmutated flag rate {cl['flag_rate']:.2f} > 0.10")); r3 += " FLAG-FAIL"
        print(f"{fam:9s}{eps:6s} {str(nl):5s} {cl['p90']:9.3g} | {cl['cover_loo']:.3f} {cl['cover_nbr']:.3f} {cl['cover_spread']:.3f}, "
              f"{mu['cover_loo']:.3f} {mu['cover_nbr']:.3f} {mu['cover_spread']:.3f} | {str(nlm):5s} {mu['caught_interior']:.2f} {cl['flag_rate']:.2f}{r3}")
print()
print("rule 1 (accuracy in noise-limited cells, p90 <= 10 eps):", "PASS" if not fail[1] else f"FAIL {fail[1]}")
ok2 = [k for k, v in valid.items() if v]
print("rule 2 (an error bar covers in >= 90% of trials in every full cell, clean and mutated):", f"PASS for {ok2}" if ok2 else "FAIL for all")
print("rule 3 (noise-limited cells: interior shift caught >= 90%, unmutated flag <= 10%):", "PASS" if not fail[3] else f"FAIL in {len(fail[3])} checks")
for f in fail[3]:
    print("   ", *f)
print("TEST:", "PASS" if not fail[1] and ok2 and not fail[3] else "FAIL")
