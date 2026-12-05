#!/usr/bin/env python3
"""rules_read.py DIAG.json...: at every iterate of a replay (the path of ls "dz"), the first trial lam each acceptance rule would take, read from
the recorded trials, not run: dz (max|dz_t| < max|dz_0|, the polish's rule), F (Armijo on the 2-norm of F, ls "F"), dDelta (|dDelta_t| < |dDelta_0|),
proj (max|dz_t| with the iterate's weak Delta-free directions removed, against the same at the iterate). None: no recorded lam passes."""
import json
import sys


def first(trials, ok):
    for t in trials:
        if "exception" not in t and ok(t):
            return t["lam"]
    return None


for p in sys.argv[1:]:
    r = json.load(open(p))
    print(f"== {p}")
    for b in r["iters"]:
        T = b.get("trials")
        if not T:
            continue
        d0 = abs(b["dDelta"])
        print(f" it {b['it']}: dz {first(T, lambda t: t['ratio_dz'] < 1 or t['F'] <= 1e-50)}  F {first(T, lambda t: t['armijo'])}  "
              f"dDelta {first(T, lambda t: abs(t['dDelta']) < d0)}  proj {first(T, lambda t: t['ratio_proj'] is not None and t['ratio_proj'] < 1)}"
              f"   (path took lam {b.get('lam', 'none: stalled')})")
