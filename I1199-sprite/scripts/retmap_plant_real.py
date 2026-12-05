"""Planted closed orbit inside a real state's field (#1202 acceptance, the control that must fire on real data).
The grid of c(xi, theta) of a real state (D 3.0425, M 320; the warped chart x = xi + h beta on [0.01, 0.02]) gets, near
x*(theta) = 0.0143 + 0.002 sin 2 theta (a curve in x), the local change, with y = x(xi, theta) - x*(theta) and xi*(theta) the xi of x*:
    c'(xi, theta) = c + [ (x* - omega x*' - c(xi*, theta)) + k y + delta ] exp(-(y/sigma)^2),   k = 0.3, sigma = 0.004,
so that c'(xi*, theta) = x* - omega x*' + delta. For delta = 0 the curve x* is a closed ray of period pi, with transverse rate set by the real
field's c_x and by k. Scan: x0 in [0.0115, 0.0175] (61 points; a first run with [0.0125, 0.0165] missed x*(3 pi/4) = 0.0123), the four phases, both directions, the map over pi.
Bars written before the run:
  plant (delta 0):  one of the sign changes of P over pi (backward map: every x0 finite) sits at x*(th0) within 2e-5 at each phase (the plant's
                    curvature makes a second, unstable closed ray near x* - 1e-3: all sign changes are listed);
  moved off (delta = 0.01: the shifted equilibrium lies outside the Gaussian): no sign change of the backward map, and min P > 0;
  real field, no plant: no sign change of the backward map, min P > 0 (the finding).
Control (must fail the plant bar): --mutate=sign.
usage: retmap_plant_real.py [--mutate=sign]"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import retmap as R  # noqa: E402

mut = ""
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        mut = a.split("=")[1]
z = np.load("/home/sprite/out1199/data/rm_D3.0425_M320.npz")
meta = json.loads(str(z["meta"]))
xi, C0, M, h = z["xi"], z["C"], meta["M"], z["h"]
om = 2 * np.pi / meta["Delta"]
th = np.pi * np.arange(M) / M
xstar = lambda t: 0.0143 + 0.002 * np.sin(2 * t)  # noqa: E731
dxstar = lambda t: 0.004 * np.cos(2 * t)  # noqa: E731
k, sig = 0.3, 0.004
x0s = np.linspace(0.0115, 0.0175, 61)
phases = [0.0, np.pi / 4, np.pi / 2, 3 * np.pi / 4]
fail = []
BE = np.array([R.beta(v)[0] for v in xi])


def build(delta, plant=True):
    C = C0.copy()
    if not plant:
        return C
    for j, t in enumerate(th):
        xcol = xi + h[j] * BE  # x on the xi grid at this angle
        xs = xstar(t)
        cstar = np.interp(xs, xcol, C0[:, j])
        g = xs - om * dxstar(t) - cstar
        y = xcol - xs
        C[:, j] = C0[:, j] + (g + k * y + delta) * np.exp(-(y / sig) ** 2)
    return C


for name, delta, plant in (("plant", 0.0, True), ("moved off", 0.01, True), ("real field", 0.0, False)):
    F = R.CField(xi, build(delta, plant), z["h"], z["hp"], om, mutate=mut)
    Rm, hits = R.scan(F, x0s, phases, directions=(1, -1), periods=(np.pi,))
    for a, d in enumerate((1, -1)):
        for b, th0 in enumerate(phases):
            P = Rm[a, b, :, 0]
            ok = np.isfinite(P)
            s = np.sign(P[ok])
            cross = np.where(s[1:] * s[:-1] < 0)[0]
            zs = [x0s[ok][i] - P[ok][i] * (x0s[ok][i + 1] - x0s[ok][i]) / (P[ok][i + 1] - P[ok][i]) for i in cross]
            pred = xstar(th0)
            xz = min(zs, key=lambda v: abs(v - pred)) if zs else np.nan
            mn = float(np.nanmin(P)) if ok.any() else np.nan
            if d == 1:  # forward: the plant attracts; orbits that fall to the axis give no value; report only
                good = True if name != "plant" else (not np.isfinite(xz)) or abs(xz - pred) < 2e-5
                note = "report"
            elif name == "plant":
                good = np.isfinite(xz) and abs(xz - pred) < 2e-5
                note = ""
            else:
                good = (not np.isfinite(xz)) and mn > 0 and ok.all()
                note = ""
            print("%-10s %-8s phase %.3f: finite %2d/61  sign changes at %s (x*(th0) %.6f)  min P %.4f  %s %s" % (
                name, "forward" if d == 1 else "backward", th0, ok.sum(), ", ".join("%.6f" % v for v in zs) if zs else "none", pred, mn, "ok" if good else "FAIL", note))
            if not good:
                fail.append((name, d, th0))
print("RESULT", "all pass" if not fail else "FAILED %d" % len(fail), "(mutate=%s)" % (mut or "none"))
sys.exit(1 if fail else 0)
