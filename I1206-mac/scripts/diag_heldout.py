#!/usr/bin/env python3
"""#1206 diagnostic (criteria.md Amendment 3): why the in-class plant S1 fails rule (b) with noise.

For the noisy S1 plant (seeds 1-2) at several K: the held-out direct rows H_d's residual r_i/sigma_i, the formal predictive variance
v_i = w_i^T N^-1 w_i (w_i = T_i / sigma_i, N the held-out fit's normal matrix, 1024 bits), and z_i = r_i / sqrt(1 + v_i), which is N(0, 1)
when the fit is the right model. Then the same for leave-one-out over every direct row: the fit leaves out only that row.
Plant data only; no real values are read.
    python3 diag_heldout.py [--K 28,32,36,40] [--seeds 2]
"""
import os
import sys

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import plants as P  # noqa: E402
import scan_lib as S  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
Ks = [int(k) for k in arg("--K", "28,32,36,40").split(",")]
BITS = 1024


def pred_var(sy, T, i):
    """v_i = w_i^T N^-1 w_i at the 1024-bit system sy, w_i = T_i / sigma_i"""
    ctx.prec = BITS
    Ni = sy.N.inv()
    w = [t / arb(sy.rows[i].sigma) for t in T[i][:sy.K + 1]]
    return float(sum((w[a] * Ni[a, b].mid() * w[b] for a in range(sy.K + 1) for b in range(sy.K + 1)), arb(0)))


def main():
    rows = R.load_rows("fae52d9b", P.TILTED)
    Tfull = R.basis(rows, -18.2, max(Ks), BITS)
    vals = P.plant_values("S1", rows)
    fit = R.indices(rows, ("fit",))
    hd = R.indices(rows, ("Hd",))
    direct = [i for i, r in enumerate(rows) if r.group == "direct" and r.role in ("fit", "Hd") and r.D != R.VACUOUS_D]
    for seed in range(1, int(arg("--seeds", 2)) + 1):
        y = P.noisy(vals, rows, seed)
        for K in Ks:
            sy = R.System(rows, Tfull, fit, K, BITS)
            c = sy.solve(y)
            r = sy.resid(c, hd, y)
            v = [pred_var(sy, Tfull, i) for i in hd]
            z = r / np.sqrt(1 + np.array(v))
            print(f"\nseed {seed} K {K}: H_d fixed set ({len(fit)} fit rows, {sum(1 for i in fit if rows[i].group == 'direct')} direct)")
            print("   D          sigma     r/sigma    v_i        z")
            for i, ri, vi, zi in zip(hd, r, v, z):
                print(f"{rows[i].D:8.0f} {rows[i].sigma:10.2e} {ri:10.3g} {vi:10.3g} {zi:8.2f}")
            print(f"   max |r| {np.abs(r).max():.3g}, max |z| {np.abs(z).max():.2f}")
            loo_r, loo_v = [], []
            for i in direct:
                use = [j for j in R.indices(rows, ("fit", "Hd")) if j != i]
                s1 = R.System(rows, Tfull, use, K, BITS)
                c1 = s1.solve(y)
                loo_r.append(float(s1.resid(c1, [i], y)[0]))
                loo_v.append(pred_var(s1, Tfull, i))
            loo_r, loo_v = np.array(loo_r), np.array(loo_v)
            z1 = loo_r / np.sqrt(1 + loo_v)
            worst = int(np.argmax(np.abs(loo_r)))
            print(f"   leave-one-out over {len(direct)} direct rows: max |r| {np.abs(loo_r).max():.3g} at D {rows[direct[worst]].D:.0f}, "
                  f"max v {loo_v.max():.3g}, max |z| {np.abs(z1).max():.2f}, rows with |r| > 3.5: {int((np.abs(loo_r) > S.MAXS).sum())}")


if __name__ == "__main__":
    main()
