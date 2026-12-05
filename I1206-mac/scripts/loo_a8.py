#!/usr/bin/env python3
"""#1206 Amendment 8: leave-one-out over the seven full solves of D 100 to 206 (the gap rows), rows at --commit.

Every row is in the fit (the A8 final fit); each gap row is left out in turn and predicted from the rest:
r (absolute), r/sigma, v = w^T N^-1 w and z = r / (sigma sqrt(1 + v)), as diag_real_loo.py.
    HP_ROOT=<main> python3 loo_a8.py --tilted ../step1/tilted_points_a7.csv --commit 36a689988 [--K 48,56]
"""
import os
import sys

import numpy as np
from flint import ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import scan_lib as S  # noqa: E402
import scan_real as SR  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
BITS = 1024


def main():
    Ks = [int(k) for k in arg("--K", "48,56").split(",")]
    rows = SR.load(1e-25, 1.0, True, arg("--tilted", None), commit=arg("--commit", None))
    ctx.prec = BITS
    T = R.basis(rows, -18.2, max(Ks), BITS)
    base = R.indices(rows, ("fit", "Ht", "Hd"))
    cand = [i for i in base if rows[i].group == "direct" and 99 <= rows[i].D <= 210]
    print(f"{len(base)} rows; gap rows left out in turn: {[round(rows[i].D, 4) for i in cand]}")
    y = [r.y for r in rows]
    for K in Ks:
        print(f"\nK {K}")
        print("      D       sigma       r (abs)     r/sigma        v          z")
        for i in cand:
            use = [j for j in base if j != i]
            sy = R.System(rows, T, use, K, BITS)
            c = sy.solve(y)
            rr = float(sy.resid(c, [i], y)[0])
            v = float(S.pred_var(sy, [i])[0])
            s = rows[i].sigma
            print(f"{rows[i].D:10.4f} {s:10.2e} {rr * s:12.3e} {rr:11.3g} {v:10.3g} {rr / np.sqrt(1 + v):10.3g}", flush=True)


if __name__ == "__main__":
    main()
