#!/usr/bin/env python3
"""#1206 A9 diagnostics, part 2: (1) the real A7 and A8 K 48 fits' own sd sqrt(t^T N^-1 t) at D 3.028 and 3.026 (N^-1 t by the
preconditioned ball solve at 1024 bits), and the misses of a8/predict scored against sqrt(sigma^2 + sd^2); (2) the plant seed 2 seam
(K_b 32, K_t 40) on the full 61-point grid."""
import json, os, sys
import numpy as np
from flint import arb, arb_mat, ctx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split_a9 as A  # noqa: E402
R = A.R
rows, TB, TV, B, T, iov = A.setup()
def fstd(sy, Ds):
    t = R.basis([R.Row(float(Ds), Ds, arb(0), 1.0, "eval")], A.NS, sy.K, sy.bits)[0]
    ctx.prec = sy.bits
    x = sy.N.solve(arb_mat([[ti] for ti in t[:sy.K + 1]]), algorithm="precond")
    q = sum((t[a] * x[a, 0] for a in range(sy.K + 1)), arb(0))
    return float(q.mid()) ** 0.5, float(q.rad())
allr = list(range(len(rows)))
gap = [i for i in allr if rows[i].group == "direct" and 99 <= rows[i].D <= 210]
a7 = [i for i in allr if i not in gap]
print(f"A7 rows {len(a7)}, A8 rows {len(allr)}")
MISS = {("A7", "3.028"): 2.07e-9, ("A7", "3.026"): 4.7e-9, ("A8", "3.028"): 3.04e-8, ("A8", "3.026"): 1.07e-7}
for name, use in (("A7", a7), ("A8", allr)):
    sy = R.System(rows, TV, use, 48, A.VBITS)
    for p in ("3.028", "3.026"):
        sd, rad = fstd(sy, p)
        s = A.sigma_low(p)
        m = MISS[(name, p)]
        print(f"  {name} K 48 at D {p}: fit sd {sd:.3e} (ball radius of sd^2 {rad:.1e}), sigma {s:.3e}, |miss| {m:.3e},"
              f" miss/sigma {m / s:.2f}, miss/sqrt(sigma^2 + sd^2) {m / (s * s + sd * sd) ** 0.5:.2f}")
j = json.load(open(os.path.join(os.path.dirname(R.__file__), "data", "formula_cut_refit_ns-18.2_K56_allrows.json")))
ctx.prec = A.BITS
c56 = [arb(s) for s in j["c"]]
truth = [A.at(c56, r.Ds) for r in rows]
g = np.random.default_rng(2)
y = [truth[i] + arb(float(rows[i].sigma * g.standard_normal())) for i in range(len(rows))]
cb, ct = B.fin[32].solve(y), T.fin[40].solve(y)
print("\nseam, plant seed 2: the grid points where |B - T| > 1e-13")
for k in range(61):
    p = f"{6 + k / 10:.1f}"
    t_ = A.at(c56, p)
    b_, t2 = float(A.at(cb, p) - t_), float(A.at(ct, p) - t_)
    if abs(b_ - t2) > 1e-13:
        print(f"  D {p}: B - truth {b_:.2e}, T - truth {t2:.2e}")
print("rows of B or T with 6 <= D <= 6.5:", [(rows[i].Ds, f"{rows[i].sigma:.1e}") for i in iov if rows[i].D <= 6.5])
