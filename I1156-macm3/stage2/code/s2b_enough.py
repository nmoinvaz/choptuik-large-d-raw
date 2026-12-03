#!/usr/bin/env python3
"""#1156 stage 2, follow-up (b): is a capped job's bracket enough for the registered reading? Written before (b)'s
jobs end, at t5's request, and applied only if the driver's cap stops a job.

    python3 s2b_enough.py selftest S2_RUNS [--mutate=stop]
    python3 s2b_enough.py PREFIX

Enough when all three hold for the job's best subcritical run (its _central_sub.npy) and its records:
  1 rule R's window ends at its 5 dx stop (a triple with T* - t_c < 5 dx is reached), so the window is cut by the
    grid, not by the run leaving the critical solution first, and a narrower bracket would not lengthen it;
  2 rule R keeps at least one triple;
  3 rule G's fit has at least 3 dispersing runs with (A* - A) / A* in [1e-8, 1e-2].
The functions are i1156_s2_verdict.py's, unchanged. selftest: all 17 stage-2 jobs (brackets below 1e-13) must read
enough, and stage 2's D 24.07972 dx 2e-4 width-0.5 field cut at its first kept triple's t_c (the run stopped before
its window ends) must not. --mutate=stop drops the 5 dx stop (LO = 0), and the selftest must then fail.
Exit 0 when enough (or the selftest passes), 1 otherwise.
"""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i1156_s2_verdict as V  # noqa: E402

if "--mutate=stop" in sys.argv:
    V.LO = 0.0
args = [a for a in sys.argv[1:] if not a.startswith("--")]


def enough(c, rows, res):
    dx = res["dx"]
    trip = V.triples(c[:, 0], c[:, 1])
    stop = next((k for k, (tc, De, Ts) in enumerate(trip) if Ts - tc < V.LO * dx), None)
    sel = V.rule_r(trip, dx)
    G, nG = V.rule_g(rows, res["A_lo"], res["A_hi"])
    ok = stop is not None and len(sel) >= 1 and nG >= 3
    return ok, dict(rel_bracket=f"{res['rel']:.2e}", capped=res["capped"], triples=len(trip),
                    stop_at_triple=stop, kept=len(sel), gamma_points=nG, enough=int(ok))


def load(p):
    return (np.load(p + "_central_sub.npy"), [json.loads(x) for x in open(p + "_bisect.jsonl")],
            json.load(open(p + "_result.json")))


if args[0] == "selftest":
    good = True
    for f in sorted(glob.glob(os.path.join(args[1], "s2_*_result.json"))):
        p = f[:-len("_result.json")]
        ok, d = enough(*load(p))
        good &= ok
        print(f"{os.path.basename(p):30s} {d}")
    c, rows, res = load(os.path.join(args[1], "s2_D24.0797_dx0.0002_w0.5"))
    trip = V.triples(c[:, 0], c[:, 1])
    tc0 = next(tc for tc, De, Ts in trip if Ts - tc <= V.HI)
    ok, d = enough(c[c[:, 0] < tc0], rows, res)
    good &= not ok
    print(f"planted: D 24.08 dx 2e-4 w0.5 cut at t {tc0:.6f}: {d} (must not be enough)")
    print(f"selftest {'PASS' if good else 'FAIL'}")
    sys.exit(0 if good else 1)

ok, d = enough(*load(args[0]))
print(os.path.basename(args[0]), d)
sys.exit(0 if ok else 1)
