"""Calibrate Delta(384) - Delta(320) against the band-edge tail of the M 320 state (rn pairs), then project to the nh march states.
    python calibrate.py band_tail_all.json [--control]
Model: dDelta = c * T^g, T = largest amplitude over k in [0.9375 M, M] in the valley's two node blocks (absolute, not relative to the largest mode).
Fits g free (log-log, 4 points) and c with g = 2; leave-one-out of c(g=2); --control permutes the D order of dDelta (must break the spread of c)."""
import json, sys
import numpy as np

R = json.load(open(sys.argv[1]))
ctrl = "--control" in sys.argv
by = {}
for r in R:
    by.setdefault(round(r["D"], 4), {})[r["M"]] = r
Ds = sorted(d for d in by if 320 in by[d] and 384 in by[d])
dd = np.array([by[d][384]["Delta"] - by[d][320]["Delta"] for d in Ds])
T = np.array([by[d][320]["valley"]["T"] for d in Ds])
Rr = np.array([by[d][320]["valley"]["R"] for d in Ds])
T384 = np.array([by[d][384]["valley"]["T"] for d in Ds])
if ctrl:
    dd = dd[::-1].copy()
print("D", Ds); print("dDelta", dd)
for name, x in (("T", T), ("R", Rr)):
    g, lc = np.polyfit(np.log(x), np.log(np.abs(dd)), 1)
    print(f"free exponent vs {name}: g {g:.3f}  c {np.exp(lc):.4g}")
c = np.abs(dd) / T ** 2
print("c(g=2) per D:", c, f"mean {c.mean():.4g} spread {c.std(ddof=1) / c.mean():.2%}")
loo = []
for i in range(len(Ds)):
    cc = np.delete(c, i).mean()
    loo.append(cc * T[i] ** 2 / abs(dd[i]) - 1)
print("leave-one-out relative error of the predicted dDelta:", np.round(loo, 3))
# does the finer state's own edge content shrink dDelta?  dDelta vs T320^2 - T384^2
c2 = np.abs(dd) / (T ** 2 - T384 ** 2)
print("c with T320^2 - T384^2:", c2, f"spread {c2.std(ddof=1) / c2.mean():.2%}")
if not ctrl:
    cm, g = c.mean(), 2.0
    gfree, lc = np.polyfit(np.log(T), np.log(np.abs(dd)), 1)
    print("\nprojection to nh states (estimate, cross-chart):  dDelta = -c T^2  with c from the mean and the +-1 sigma of c; and the free-exponent form")
    print("D        T            dDelta(c T^2)   range(c +-1s)           free-g        stateD Delta")
    for r in R:
        if r["M"] == 320 and r["D"] < 3.0151:
            t = r["valley"]["T"]
            s = c.std(ddof=1)
            print(f"{r['D']:<8g} {t:.4e}   {-cm * t * t:.3e}     [{-(cm + s) * t * t:.3e}, {-(cm - s) * t * t:.3e}]  {-np.exp(lc) * t ** gfree:.3e}   {r['Delta']:.9f}")
