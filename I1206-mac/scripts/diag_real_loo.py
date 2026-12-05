#!/usr/bin/env python3
"""#1206 diagnostic (criteria.md Amendment 4): which real direct rows can the others not predict?

Rows as the primary scan (H_d in the fit here, the seven excluded rows out). For each K, the fit uses every fit row and H_d but one; the
left-out row is predicted: r (absolute), r/sigma, v = w^T N^-1 w (1024 bits) and z = r / (sigma sqrt(1 + v)). Over the direct rows at D >= 245
and over every tilted row. Reported, not a rule.
    python3 diag_real_loo.py [--ns -18.2] [--K 40,48] [--Dmin 245]
"""
import os
import sys

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import plants as P  # noqa: E402
import scan_lib as S  # noqa: E402
import scan_real as SR  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
BITS = 1024


def main():
    ns, Ks, dmin = float(arg("--ns", -18.2)), [int(k) for k in arg("--K", "40,48").split(",")], float(arg("--Dmin", 245))
    rows = SR.load(1e-25, 1.0, False)
    ctx.prec = BITS
    T = R.basis(rows, ns, max(Ks), BITS)
    base = R.indices(rows, ("fit", "Ht", "Hd"))
    cand = [i for i in base if (rows[i].group == "direct" and rows[i].D >= dmin) or rows[i].group == "tilted"]
    y = [r.y for r in rows]
    for K in Ks:
        print(f"\nn_s {ns:g} K {K}: leave-one-out, {len(base)} rows, {len(cand)} left out in turn")
        print("      D       group     sigma       r (abs)     r/sigma        v          z")
        for i in cand:
            use = [j for j in base if j != i]
            sy = R.System(rows, T, use, K, BITS)
            c = sy.solve(y)
            rr = float(sy.resid(c, [i], y)[0])
            v = float(S.pred_var(sy, [i])[0])
            s = rows[i].sigma
            print(f"{rows[i].D:10.4f} {rows[i].group:8s} {s:10.2e} {rr * s:12.3e} {rr:11.3g} {v:10.3g} {rr / np.sqrt(1 + v):10.3g}")


if __name__ == "__main__":
    main()
