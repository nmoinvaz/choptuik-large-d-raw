#!/usr/bin/env python3
"""#1206 A9 diagnostics after the planted check failed (a9/plants.out): (1) the single-series fit (A7's path, every row) on the same
plants, at K 48 and 56, error against the truth at the S1 and S2 points; (2) the fit's own standard deviation sqrt(t^T N^-1 t) at
D 3.028 and 3.026 for the single fits and for B; (3) where the seam differs: B - truth and T - truth on the [6, 12] grid; (4) v at
T K 56 at 256 against 1024 bits."""
import json, os, sys
import numpy as np
from flint import arb, ctx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split_a9 as A  # noqa: E402
R = A.R
rows, TB, TV, B, T, iov = A.setup()
j = json.load(open(os.path.join(os.path.dirname(R.__file__), "data", "formula_cut_refit_ns-18.2_K56_allrows.json")))
ctx.prec = A.BITS
c56 = [arb(s) for s in j["c"]]
truth = [A.at(c56, r.Ds) for r in rows]
pts = ("3.031", "3.028", "3.026", "100", "125", "150")
tv = {p: A.at(c56, p) for p in pts}
allr = list(range(len(rows)))
def fstd(sy, Ds):
    t = R.basis([R.Row(float(Ds), Ds, arb(0), 1.0, "eval")], A.NS, sy.K, sy.bits)[0]
    ctx.prec = sy.bits
    Ni = sy.N.inv()
    return float(abs(sum((t[a] * Ni[a, b].mid() * t[b] for a in range(sy.K + 1) for b in range(sy.K + 1)), arb(0))).sqrt())
print("\n(1) single series on every row (A7's path), plant error against the truth")
single = {K: R.System(rows, TB, allr, K, A.BITS) for K in (48, 56)}
for seed in (1, 2, 3):
    g = np.random.default_rng(seed)
    y = [truth[i] + arb(float(rows[i].sigma * g.standard_normal())) for i in range(len(rows))]
    for K, sy in single.items():
        c = sy.solve(y)
        print(f"  seed {seed} K {K}: " + ", ".join(f"D {p} {float(A.at(c, p) - tv[p]):.2e}" for p in pts))
    if seed == 2:
        y2 = y
print("\n(2) the fit's own sd sqrt(t^T N^-1 t) (no noise model beyond the rows' sigma)")
V1024 = {K: R.System(rows, TV, allr, K, A.VBITS) for K in (48, 56)}
for K, sy in V1024.items():
    print(f"  single K {K}: " + ", ".join(f"D {p} {fstd(sy, p):.2e}" for p in ("3.028", "3.026")))
for K in (28, 32):
    sy = R.System(rows, TV, B.idx, K, A.VBITS)
    print(f"  B K {K}: " + ", ".join(f"D {p} {fstd(sy, p):.2e}" for p in ("3.028", "3.026")))
print(f"  sigma model3x: D 3.028 {A.sigma_low('3.028'):.2e}, D 3.026 {A.sigma_low('3.026'):.2e}")
print("\n(3) seam, plant seed 2 at K_b 32, K_t 40: B - truth, T - truth")
cb, ct = B.fin[32].solve(y2), T.fin[40].solve(y2)
for g_ in [f"{6 + j / 2:.1f}" for j in range(13)]:
    t_ = A.at(c56, g_)
    print(f"  D {g_:5s}: B {float(A.at(cb, g_) - t_):10.2e}  T {float(A.at(ct, g_) - t_):10.2e}")
print("\n(4) v at H_d for T K 56: 256 against 1024 bits")
use_h = [i for i in T.idx if i not in T.held]
for bits, TT in ((256, TB), (1024, TV)):
    sy = R.System(rows, TT, use_h, 56, bits)
    print(f"  {bits}: " + " ".join(f"{v:.3g}" for v in A.S.pred_var(sy, T.held)))
