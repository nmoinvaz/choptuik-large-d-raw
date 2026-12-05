"""h = 0 control: the warped recursion with no tilt equals hp's x-chart recursion (#1196 disc.coeffs) on a stored state.
Float64 coefficients are noise beyond order 5 to 10 here (#1196 section 4.3: two operation orders differ by a factor ~100 more at each
order), so the bar is on orders 0..4 only: 1e-8 relative in float64 and 1e-11 in longdouble, and the longdouble differences must be at least
100 times smaller than float64's at orders 2..4 (rounding, not a different equation). Control --mutate=nh (n/2 -> n in the warped
recursion) must exceed both bars.
usage: h0_check.py STATE.npz XA [--mutate=nh]"""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/out1196/scripts")
import disc as Dc  # noqa: E402
import e1lib as L  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
mut = opt.get("mutate", "")
S = L.load(args[0])
xa = float(args[1])
nd = [n for n in S["nodes"] if abs(n["x"] - xa) < 1e-12][0]
D, Delta = S["D"], S["Delta"]
lam = 2e-5
fail = False
pers = {}
for dt, K, kmax, bar in ((np.float64, 8, 4, 1e-8), (np.longdouble, 8, 4, 1e-11)):
    P0 = Dc.coeffs(D, Delta, nd, K, lam, "", dt)
    P1 = W.coeffs_w(D, Delta, nd, K, lam, None, mut, dt)
    per = []
    for k in range(kmax + 1):
        per.append(max(float(np.max(np.abs(A[k] - B[k])) / (np.max(np.abs(A[k])) + 1e-300)) for A, B in zip(P0, P1)))
    worst = max(per)
    pers[np.dtype(dt).name] = per
    print("h=0 warped vs x-chart recursion, %s node %g, %s, mutate=%s, orders 0..%d: worst relative difference %.2e (bar %.0e); per order: %s" % (
        args[0].split("/")[-1], xa, np.dtype(dt).name, mut or "none", kmax, worst, bar, ["%.1e" % v for v in per]))
    fail |= worst > bar
ratio = [pers["float64"][k] / max(pers["float128"][k], 1e-30) for k in (2, 3, 4)]
print("float64 / longdouble difference at orders 2, 3, 4: %s (bar >= 100)" % ["%.0f" % r for r in ratio])
fail |= min(ratio) < 100
# with a nonzero tilt at the node 0.01 orders 0 and 1 are unchanged (x = xi, x_xi = 1 there) and order 2 changes
tilt = W.make_tilt(S, A=1.45e-3, kappa=5.5)
if abs(xa - W.XA) < 1e-12 and not mut:
    P0 = Dc.coeffs(D, Delta, nd, 4, lam)
    P2 = W.coeffs_w(D, Delta, nd, 4, lam, tilt)
    d = [float(np.max(np.abs(P0[3][k] - P2[3][k])) / np.max(np.abs(P0[3][k]))) for k in range(5)]
    print("tilted vs x chart at the node 0.01 (A 1.45e-3), field c, relative difference per order 0..4:", ["%.1e" % v for v in d])
sys.exit(1 if fail else 0)
