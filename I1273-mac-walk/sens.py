"""Sensitivity of the readings to the walk's row density (reported, not a reading): the same rule on (a) the 59 rows,
(b) all 117, (c) the 59 plus every 8th walk row from the lowest (2.5e-4 apart, the first table's spacing at its low end),
(d) the 59 plus the lowest walk row only; and the walk rows' mean residual from each beta line."""
import math, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import lowD_endgame as g
e, F, b = g.load(sys.argv[2])
walk = np.where(e < 0.011 - 1e-12)[0]          # ascending D: walk[0] is the lowest
old = np.where(e >= 0.011 - 1e-12)[0]
sets = {"59 rows": old, "117 rows": np.arange(len(e)), "59 + every 8th walk row": np.r_[walk[::8], old],
        "59 + lowest walk row": np.r_[walk[:1], old]}
for name, idx in sets.items():
    idx = np.sort(idx)
    ee, FF, bb = e[idx], F[idx], b[idx]
    got, extra = g.choose(ee, FF)
    res = {w: g.fits(ee, FF, w) for w in g.WINDOWS}
    m = ee <= 0.1
    xL, rL = g.lin(np.c_[np.ones(m.sum()), -np.log(ee[m])], FF[m])
    xb, rb = g.lin(np.c_[np.ones(m.sum()), np.sqrt(ee[m])], bb[m] / np.sqrt(ee[m]))
    bw = [res[w]["L"]["x"][1] for w in g.WINDOWS]
    print(f"{name} ({len(idx)}): reading {got}; L b over e<=0.05/0.1/0.2 {bw[0]:.3f} {bw[1]:.3f} {bw[2]:.3f} "
          f"(spread {max(bw) / min(bw) - 1:.2%}); L on e<=0.1: {xL[1]:.3f} ln(1/e) {xL[0]:+.2f}, rms {math.sqrt(np.mean(rL**2)):.3f}; "
          f"beta/sqrt(e) = {xb[0]:.4f} {xb[1]:+.4f} sqrt(e) ({m.sum()} rows, rms {math.sqrt(np.mean(rb**2)):.1e})")
    if name in ("59 rows", "117 rows"):
        sw = np.sqrt(e[walk])
        r = b[walk] / sw - (xb[0] + xb[1] * sw)
        print(f"   walk rows about this beta line: mean {r.mean():+.2e}, from {r.min():+.2e} to {r.max():+.2e}")
print("local slope -d|F1|/d ln e between the rule's neighbours (at least 0.0009 apart in e), on D <= 3.03:")
last = 0
for i in range(1, len(e)):
    if e[i] - e[last] < 0.0009:
        continue
    if e[i] <= 0.03 + 1e-12:
        q = -math.log(F[i] / F[last]) / math.log(e[i] / e[last])
        s = -(F[i] - F[last]) / math.log(e[i] / e[last])
        print(f"  D {3 + (e[i] + e[last]) / 2:.5f}: q {q:.4f}, slope {s:.2f}")
    last = i
m = (e <= 0.1) & (e >= 0.011 - 1e-12)
x, r = g.lin(np.c_[np.ones(m.sum()), -np.log(e[m])], F[m])
lo = int(np.argmin(e))
pred = x[0] - x[1] * math.log(e[lo])
print(f"the 59 rows' logarithm on D <= 3.1 ({x[1]:.3f} ln(1/e) {x[0]:+.2f}, rms {math.sqrt(np.mean(r ** 2)):.3f}) at the lowest D "
      f"{3 + e[lo]:.8f}: {pred:.3f} against {F[lo]:.3f}, residual {F[lo] - pred:+.3f}")
i = int(np.argmax(np.where(e <= 0.1, b / np.sqrt(e), -1)))
print(f"beta/sqrt(e) on D <= 3.1: largest {b[i] / math.sqrt(e[i]):.6f} at D {3 + e[i]:.6g}, lowest D {3 + e[lo]:.8f}: "
      f"{b[lo] / math.sqrt(e[lo]):.6f}")
