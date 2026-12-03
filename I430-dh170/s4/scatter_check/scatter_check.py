#!/usr/bin/env python3
"""I430 step 4, prototype (not graded, no criteria): is the planted noise of planted_dinf.make the real scatter?

For the real points and for planted null seeds, the rms of the degree-18 1/D residuals over the cleaned points of
10 <= D <= 61.03, per D band. 'plain' is planted_dinf.make as the grids use it (sigma 1e-16 for D <= 60.1, 7e-16
above). 'scaled' adds independent Gaussian noise that lifts sigma by SC_G per band (4.4 up to D 35, 11 up to D 45,
1 above: the real/plain ratios of the plain seed 1). Run from hp/ of the code checkout:
    python3 scatter_check.py [codedir]        (about 5 minutes)
"""
import random
import sys

CODE = sys.argv[1] if len(sys.argv) > 1 else "."
sys.path.insert(0, CODE)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402

import dd_fits_mp as F  # noqa: E402
import fractional_powers as FP  # noqa: E402
import planted_dinf as PD  # noqa: E402

mp.mp.dps = 60
SC_G = ((35, 4.4), (45, 11.0), (1e9, 1.0))
BANDS = ((10, 35), (35, 45), (45, 61.03))


def factor(d):
    return next(g for top, g in SC_G if d <= top)


def band_rms(pts, allD, err, label):
    base = F.clean(pts, [d for d in allD if 10 <= d <= 61.03], verbose=False)
    ev, res, _ = F.fit(pts, base, "1/D", 18)
    print(f"{label}: kept {len(base)} of {sum(1 for d in allD if 10 <= d <= 61.03)}, max residual {float(res):.3e}")
    out = []
    for lo, hi in BANDS:
        ds = [d for d in base if (d >= lo if lo == 10 else d > lo) and d <= hi]
        r = [float(pts[d] - ev(mp.mpf(d))) for d in ds]
        e = [err[round(d, 6)] for d in ds if round(d, 6) in err]
        out.append(float(np.sqrt(np.mean(np.square(r)))))
        print(f"   D {lo:g}-{hi:g}: n {len(r):4d}  rms {out[-1]:.2e}  median|r| {np.median(np.abs(r)):.2e}  "
              f"median Delta_err {np.median(e) if e else float('nan'):.2e}")
    return base, ev, out


real, _ = F.load_points()
allD = sorted(real)
err = FP.load_err()
base, ev, rr = band_rms(real, allD, err, "REAL")
pts, _ = PD.make(allD, ev, None, None, seed=1)
_, _, pl = band_rms(pts, allD, err, "PLAIN seed 1")
print("   real / plain:", [f"{a / b:.2f}" for a, b in zip(rr, pl)])
for s in (1, 2):
    pts, _ = PD.make(allD, ev, None, None, seed=s)
    rng = random.Random(7000 + s)
    for d in allD:
        sig = 1e-16 if d <= 60.1 else 7e-16
        pts[d] += mp.mpf(rng.gauss(0, sig * (factor(d) ** 2 - 1) ** 0.5))
    _, _, sr = band_rms(pts, allD, err, f"SCALED seed {s}")
    print("   scaled / real:", [f"{a / b:.2f}" for a, b in zip(sr, rr)])
