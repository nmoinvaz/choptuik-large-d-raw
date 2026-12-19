"""Step 7's run rule on a nest record (m7/nest/zero.json), checked after every evaluation.

    python3 rule7.py REC [--mutate]

Full steps taken: (a)'s (m7/pa/zero.json it 0, before this record) and every iteration whose mode is full. For each
one, the evaluation after the H5 step that follows it is the next evaluation after the first H5 step after it.
  (1) max|g| there is lower than at the previous such evaluation;
  (2) each full step taken is at most 10 |s_prev|^2, |s| the largest component (full_step_outer, full_step_inner).
Exit 0 while both hold, 1 at the first miss. --mutate uses the factor 1 instead of 10: must exit 1 on the record of
step 6 (|s|/|s_prev|^2 = 8.2 there). --selftest runs planted records: one that holds, one whose max|g| rises and one
whose full step is too large, the last two of which must miss.
"""
import json
import os
import sys


def rule(h, s_pa, factor):
    step = lambda e: max(e["full_step_outer"], e["full_step_inner"])
    fulls = [(-1, s_pa)] + [(e["it"], step(e)) for e in h if e["mode"] == "full"]
    ok = True
    for (i0, s0), (i1, s1) in zip(fulls, fulls[1:]):
        bound = factor * s0 * s0
        good = s1 <= bound
        ok &= good
        print(f"full step at it {i1}: {s1:.3e}; bound {factor:g} x ({s0:.3e})^2 = {bound:.3e}; ratio |s|/|s_prev|^2 "
              f"{s1 / (s0 * s0):.3g}: {'ok' if good else 'MISS'}")
    post = []
    for i, _ in fulls:
        k = next((e["it"] for e in h if e["it"] > i and e["mode"] == "H5"), None)
        if k is not None and k + 1 < len(h):
            post.append((k + 1, h[k + 1]["g_max"]))
    for (j0, g0), (j1, g1) in zip(post, post[1:]):
        good = g1 < g0
        ok &= good
        print(f"max|g| after the H5 step: it {j1} {g1:.3e} against it {j0} {g0:.3e}: {'ok' if good else 'MISS'}")
    if post:
        print(f"evaluations after the H5 step that follows a full step: {[j for j, _ in post]}")
    print("RULE HOLDS" if ok else "RULE MISSED")
    return ok


def planted(gs, ss):
    modes = ["H5", "H5", "full", "H5", "full", "H5", "full"]
    return [{"it": i, "mode": m, "g_max": g, "full_step_outer": s, "full_step_inner": 0.0}
            for i, (m, g, s) in enumerate(zip(modes, gs, ss))]


if "--selftest" in sys.argv:
    good_g, good_s = [1e-2, 1e-8, 1e-10, 1e-6, 1e-15, 1e-12, 1e-22], [3e-6, 7e-5, 8e-5, 4e-8, 4e-8, 1e-14, 1e-14]
    bad_g = good_g[:6] + [1e-14]
    bad_s = good_s[:4] + [7e-8] + good_s[5:]
    res = [rule(planted(good_g, good_s), 3.1e-3, 10.0), rule(planted(bad_g, good_s), 3.1e-3, 10.0),
           rule(planted(good_g, bad_s), 3.1e-3, 10.0)]
    print("SELFTEST", "PASS" if res == [True, False, False] else f"FAIL {res}")
    sys.exit(0 if res == [True, False, False] else 1)
rec = sys.argv[1]
factor = 1.0 if "--mutate" in sys.argv else 10.0
h = json.load(open(rec))["history"]
pa = json.load(open(os.path.join(os.path.dirname(rec), "..", "pa", "zero.json")))["history"][0]
sys.exit(0 if rule(h, max(pa["full_step_outer"], pa["full_step_inner"]), factor) else 1)
