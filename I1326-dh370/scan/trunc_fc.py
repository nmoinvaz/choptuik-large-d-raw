"""trunc_fc.py [--mutate]: forecast of p1's top harmonic (M-3, M-1) over max|p1| for M 64, 80, 96, 128, 160 at D 7 .. 5.75.
Model: amp_h = exp(lnA - s h) over the odd harmonics, top = exp(lnA - s (M - 1)) / pmax. s, lnA and pmax at D come from the M 96 fits at
D 8 and 7.5 (offset) plus the D trend of the 26 M 64 states (a parabola in D through D 8.5 .. 6.875), the hindcast: M 96 fits at D 8 and 7.5
only, predicts the M 64 and M 96 tops at D 7.5 and 6.875 (actual M 64 top at 6.875 is stored). --mutate drops the D trend of s (s held at its
D 7.5 value); the hindcast of M 64 at 6.875 must then be off by more than a factor 3."""
import json, sys, numpy as np
mut = "--mutate" in sys.argv
rows = [json.loads(l) for l in open("logs/p1harm_M64.jsonl")]
rows = [r for r in rows if 6.8 < float(r["D"]) <= 8.5]
D64 = np.array([float(r["D"]) for r in rows])
fits = {k: np.polyfit(D64, [r[k] for r in rows], 2) for k in ("slope", "lnA", "pmax")}
top64 = {float(r["D"]): r["top"] for r in rows}
m96 = {8.0: dict(slope=-0.1904704205407913, lnA=-0.9268694381720268, pmax=3.1551969150768904),
       7.5: dict(slope=-0.17246132684530016, lnA=-0.8388995327459571, pmax=3.6107400246316397)}
actual96 = {8.0: 3.471486900501184e-09, 7.5: 1.2179942314460572e-08}
def at(D, k):
    return m96[7.5][k] + np.polyval(fits[k], D) - np.polyval(fits[k], 7.5)
def top(M, D):
    s = -at(D, "slope"); lnA = at(D, "lnA"); pm = at(D, "pmax")
    if mut:
        s = -m96[7.5]["slope"]
    return float(np.exp(lnA - s * (M - 1)) / pm)
print("hindcast (M 96 fits at D 7.5 + the trend of M 64 states):")
for M, D, act in ((64, 6.875, top64[6.875]), (64, 7.0, top64[7.0]), (96, 8.0, actual96[8.0]), (96, 7.5, actual96[7.5])):
    print(f"  M {M} D {D}: forecast {top(M, D):.2e}, actual {act:.2e}, actual/forecast {act / top(M, D):.2f}")
f = top(64, 6.875)
if mut and not (top64[6.875] / f > 3):
    sys.exit(1)
print("forecast p1 top harmonic (before the factor 1.3-1.8 the hindcast shows the model reads low):")
print("D      " + "".join(f"M{M:<9d}" for M in (64, 80, 96, 112, 128, 160)))
for D in (7.0, 6.5, 6.0, 5.75, 5.5):
    print(f"{D:<6g} " + "".join(f"{top(M, D):<10.1e}" for M in (64, 80, 96, 112, 128, 160)))
