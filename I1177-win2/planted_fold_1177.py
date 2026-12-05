#!/usr/bin/env python3
"""#1177: the planted fold test of criteria_rerun.md section 2, on the pilot's grid, through held_control.fold_fit.
Synthetic data only; the real sv rows enter only as the shape of family M (sigma_min,Delta^2 of the five stored rows, normalized).

    python3 planted_fold_1177.py REPO [--mutate=sign] [--grid=D1,D2,...]      REPO = a checkout of the code repository (hp/i1087/held_control.py)
"""
import sys

import numpy as np

REPO = sys.argv[1]
MUT = "--mutate=sign" in sys.argv
sys.path.insert(0, REPO + "/hp/i1087")
from held_control import fold_fit  # noqa: E402

W = 259.9033
GRID = [250.0, 255.05502977642467, 258.06797467813294, 259.89943950473935, 263.0]
PILOT = list(GRID)
for _a in sys.argv[2:]:
    if _a.startswith("--grid="):            # another grid (ascending): family M, the pilot's measured bump, is then skipped
        GRID = [float(x) for x in _a[7:].split(",")]
BELOW = [D for D in GRID if D < W - 1e-4]
NEAR, FAR = BELOW[-1], min(BELOW, key=lambda d: abs(d - (BELOW[-1] - 4.85)))   # the D nearest below W, and the one about 4.85 below it
SIG3 = [1.087927143622498e-06, 1.062130667681365e-06, 1.2960094359238446e-06, 1.4793751737714427e-06, 1.0633231507705117e-06]
M = np.array(SIG3) ** 2
M = M / np.exp(np.mean(np.log(M)))           # family M: the measured bump of sigma_min,Delta^2 (the pilot's grid only)
FAMS = ("E", "M") if GRID == PILOT else ("E",)
SEEDS = range(1, 41)
AS = [round(x, 2) for x in np.arange(-0.07, 0.0701, 0.01)]


def hfac(family, a, D):
    return np.exp(a * (D - 259.0)) if family == "E" else M[PILOT.index(D)]


def world(kind, family, a, seed, Wv=W, noise=1e-3, scale_near=1.0):
    rng = np.random.default_rng(seed)
    pts = BELOW if kind == "F" else GRID
    y = [((Wv - D) if kind == "F" else 1.0) * hfac(family, a, D) * (1 + noise * rng.standard_normal()) for D in pts]
    if scale_near != 1.0:
        y[pts.index(NEAR)] *= scale_near
    return pts, y


def dstar(pts, y):
    if MUT:
        return fold_fit([-d for d in pts], y)[0]          # the D axis reversed and not mapped back: D* comes out near -W
    return fold_fit(pts, y)[0]


ok = True


def report(label, good, detail):
    global ok
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} {label}: {detail}")


fe = {fam: [abs(dstar(*world("F", fam, a, s)) - W) for a in (AS if fam == "E" else [0.0]) for s in SEEDS] for fam in FAMS}
se = {fam: [abs(dstar(*world("S", fam, a, s)) - W) for a in ([x for x in AS if x != 0] if fam == "E" else [0.0]) for s in SEEDS] for fam in FAMS}
fmax = max(max(v) for v in fe.values())
smin = min(min(v) for v in se.values())
report("P1 every F draw within 2.0 of W", fmax <= 2.0, f"largest |D* - W| {fmax:.3f} (E {max(fe['E']):.3f}, M {max(fe.get('M', [0])):.3f}; {sum(len(v) for v in fe.values())} draws)")
report("P2 every S draw at least 5.0 from W", smin >= 5.0, f"smallest |D* - W| {smin:.2f} (E {min(se['E']):.2f}, M {min(se.get('M', [0])):.2f}; {sum(len(v) for v in se.values())} draws)")
mv = []
for a in AS:
    for s in SEEDS[:10]:
        d1 = dstar(*world("F", "E", a, s))
        d2 = dstar(*world("F", "E", a, s, Wv=260.1))
        mv.append(d2 - d1)
report("P3 W moved to 260.1: the fit follows by 0.1967 within 10% (median)", abs(np.median(mv) - 0.1967) <= 0.01967, f"median move {np.median(mv):.4f}")
c1 = [abs(dstar(*world("F", "E", 0.3, s)) - W) for s in SEEDS]
report("C1 F with a = +0.3 (outside the class): P1 must fail", max(c1) > 2.0, f"largest |D* - W| {max(c1):.2f}")
c2 = [abs(dstar(*world("F", "E", a, s, scale_near=100.0)) - W) for a in AS for s in SEEDS[:10]]
print(f"info: C2 as registered (the point at 259.8994 times 100): smallest |D* - W| {min(c2):.2f}: it does not fire (y there is 0.39, still the smallest); see the addendum")
def kill(pts, y):
    y = list(y)
    y[pts.index(NEAR)] = y[pts.index(BELOW[-2])]   # no further fall between 258.068 and 259.8994
    return pts, y
sh = [abs(dstar(*kill(*world("F", "E", a, s))) - dstar(*world("F", "E", a, s))) for a in AS for s in SEEDS[:10]]
print(f"info: the fall at 259.8994 removed from an F world moves D* by only {min(sh):.2f} to {max(sh):.2f} (median {np.median(sh):.2f}): the fit's D* is set by the first three points' "
      "approach to zero, and the point nearest W is read by R, not by the fit")
# the exponent is not identified: y ~ (W - D)^(1/2) is read as a fold too (a statement, not a criterion)
ex = [abs(dstar(BELOW, [(W - D) ** 0.5 * np.exp(a * (D - 259)) for D in BELOW]) - W) for a in AS]
print(f"info: exponent control, sigma ~ (W - D)^(1/4): |D* - W| from {min(ex):.2f} to {max(ex):.2f} (read as a fold when <= 2.0)")
# the ratio statistic
def ratio_f(a):
    return (((W - NEAR) ** 0.5) * np.exp(a * (NEAR - 259))) / (((W - FAR) ** 0.5) * np.exp(a * (FAR - 259)))
rf = [ratio_f(a) for a in AS]
rs = [np.exp(a * (NEAR - FAR)) for a in AS] + ([M[3] ** 0.5 / M[1] ** 0.5] if GRID == PILOT else [])
rfm = ((((W - NEAR) / (W - FAR)) ** 0.5) * (M[3] / M[1]) ** 0.5) if GRID == PILOT else 0.0
report("R fold worlds read FOLD (R <= 0.1)", max(rf + [rfm]) <= 0.1, f"R from {min(rf):.4f} to {max(rf + [rfm]):.4f} (family E; M gives {rfm:.4f})")
report("R smooth worlds read NO FOLD (R >= 0.3)", min(rs) >= 0.3, f"R from {min(rs):.3f} to {max(rs):.3f}")
pm = {255.05502977642467: 1.14e-32, 258.06797467813294: 4.63e-35, 259.89943950473935: 2.87e-37}
Rp = pm[259.89943950473935] / pm[255.05502977642467]
report("real positive control, the order-130 system's weakest pivot: R reads FOLD", Rp <= 0.1, f"R = {Rp:.1e}")
print("planted fold test:", "PASS" if ok else "FAIL" if not MUT else "FAIL (mutated, as required)")
sys.exit(0 if ok else 1)
