"""E1 extra: the numerical reach of form S's two series when the stored data are cut to M_cut tau points.

The stored p1, c0, m_h are resampled to M_cut tau points (a seed, not a solution of the M_cut problem) and both recursions are run in
float64 at each trial x with the z-scale lam = x^2 (centre) and w_K = 1 - x^2 (horizon), so a term is its true size at x. The series is
called convergent at x when its last term (order 400, centre; 320, horizon) is below 1e-3 of its largest term, and the reach is the
boundary of that set on the x grid (centre grid ratio 1.14, horizon grid step 0.02). The three digit levels L = 10, 26, 58 (largest
term up to 10^L, the digits lost in float64, double-double, octo-double) then coincide: a truncated system is nonlinear, so it has a
finite radius of its own (aliasing in the products), and the series stops converging before its terms grow large.
usage: reach.py STATE.npz OUT.json
"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1193/solver/factored")
import e1lib as L  # noqa: E402
from fseries import resample_even, resample_odd  # noqa: E402
from fseries_s import FactoredS  # noqa: E402

path, outp = sys.argv[1], sys.argv[2]
S = L.load(path)
D = S["D"]
om = 2 * np.pi / S["Delta"]
res = dict(path=path.split("/")[-1], D=D, M=S["M"], cuts={})
LV = (10, 26, 58)


def crossing(xs, loss, level, direction):
    """first x (scanning outward from the series' origin) at which loss exceeds level, interpolated in x; direction +1 centre, -1 horizon"""
    order = range(len(xs)) if direction > 0 else range(len(xs) - 1, -1, -1)
    prev = None
    for i in order:
        if loss[i] > level:
            if prev is None:
                return float(xs[i])
            j = prev
            f = (level - loss[j]) / (loss[i] - loss[j])
            return float(xs[j] + f * (xs[i] - xs[j]))
        prev = i
    return None  # never exceeded on the grid


xsc = np.geomspace(2e-5, 0.9, 60)
xsh = np.linspace(0.05, 0.99, 48)
for Mc in (8, 16, 32, 64):
    if Mc > S["M"]:
        continue
    p1, c0, mh = resample_odd(S["p1"], Mc), resample_even(S["c0"], Mc), resample_odd(S["mh"], Mc)
    lc = []
    for x in xsc:
        fc = FactoredS(D, Mc, kc=400, zK=x * x)
        with np.errstate(all="ignore"):
            ce = fc.centre(p1, c0, om, lam=x * x)
        U, V, c, X = ce["series"]
        lc.append(float(np.log10(max(np.max(np.abs(U)), np.max(np.abs(V)), 1e-300))))
        # a series that has not converged by order 400 is flagged by its last term
        if not np.isfinite(lc[-1]) or np.max(np.abs(U[-1])) > 1e-3 * np.max(np.abs(U)):
            lc[-1] = 1e9
    lh = []
    for x in xsh:
        fh = FactoredS(D, Mc, ks=320, zK=x * x)
        with np.errstate(all="ignore"):
            ho = fh.horizon(2 * mh, om)
        U, V, c, X = ho["series"]
        v = np.log10(max(np.max(np.abs(U)), np.max(np.abs(V)), 1e-300))
        lh.append(float(v) if np.isfinite(v) and np.max(np.abs(U[-1])) < 1e-3 * np.max(np.abs(U)) else 1e9)
    lc, lh = np.array(lc), np.array(lh)
    cut = dict(centre={str(Lv): crossing(xsc, lc, Lv, +1) for Lv in LV}, horizon={str(Lv): crossing(xsh, lh, Lv, -1) for Lv in LV},
               loss_centre_at={"%.4g" % x: float(v) for x, v in zip(xsc[::6], lc[::6])}, loss_horizon_at={"%.3g" % x: float(v) for x, v in zip(xsh[::6], lh[::6])})
    res["cuts"][str(Mc)] = cut
    cc, hh = cut["centre"]["58"], cut["horizon"]["58"]
    print("D %.4f M_cut %2d: centre converges up to x = %s ; horizon converges down to x = %s" % (
        D, Mc, ("%.4f" % cc) if cc else ">0.9", ("%.3f" % hh) if hh else "<0.05"), flush=True)
json.dump(res, open(outp, "w"), indent=1)
