"""Planted closed orbit for the return map (#1202 acceptance), through the code path of the real data (CField, orbit, scan).
Synthetic c on the xi grid and M of a real state (D 3.045, M 384), omega of that state:
    c(xi, theta) = xi - omega x*'(theta) + k (xi - x*(theta)) + delta,   x*(theta) = 0.0143 + 0.002 sin 2 theta,   k = 0.3.
Then x*(theta) - delta/k is a closed ray (period pi), dxi/dtheta = x*' - (k/omega)(xi - x* + delta/k), the map over pi is
    P(x0) = (exp(-k pi / omega) - 1) (x0 - x*(th0) + delta/k)   (forward),   analytic, with its zero at x*(th0) - delta/k.
Cases, predictions written before the run:
  P1 delta = 0:     zero at x*(th0), found to 1e-6 (all four phases, both directions);
  P2 delta = 0.003: zero at x*(th0) - 0.01, inside the scanned range [0.002, 0.04], found to 1e-6;
  P3 delta = 0.02:  zero at x*(th0) - 0.0667 < 0: outside the range; no sign change in the scan, and min |P| = |P(0.002)| to 1e-6 relative.
Controls (must fail P1's bar): mutate=sign (slope sign flipped), mutate=omega (omega scaled by 1.1).
usage: retmap_planted.py [--mutate=sign|omega]"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import retmap as R  # noqa: E402

mut = ""
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        mut = a.split("=")[1]
z = np.load("/home/sprite/out1199/data/rm_D3.045_M384.npz")
meta = json.loads(str(z["meta"]))
xi, M, om = z["xi"], meta["M"], 2 * np.pi / meta["Delta"]
th = np.pi * np.arange(M) / M
k = 0.3
xstar = lambda t: 0.0143 + 0.002 * np.sin(2 * t)  # noqa: E731
dxstar = lambda t: 0.004 * np.cos(2 * t)  # noqa: E731
bar = 1e-6
x0s = np.linspace(0.002, 0.04, 77)
phases = [0.0, np.pi / 4, np.pi / 2, 3 * np.pi / 4]
fail = []
for name, delta in (("P1", 0.0), ("P2", 0.003), ("P3", 0.02)):
    C = xi[:, None] - om * dxstar(th)[None, :] + k * (xi[:, None] - xstar(th)[None, :]) + delta
    F = R.CField(xi, C, np.zeros(M), np.zeros(M), om, mutate=mut)
    Rm, hits = R.scan(F, x0s, phases, directions=(1, -1), periods=(np.pi,))
    for a, d in enumerate((1, -1)):
        mu = np.exp(-k * np.pi / om) if d == 1 else np.exp(+k * np.pi / om)
        for b, th0 in enumerate(phases):
            P = Rm[a, b, :, 0]
            ok = np.isfinite(P)
            zero_pred = xstar(th0) - delta / k
            Ppred = (mu - 1) * (x0s - zero_pred)
            err_P = float(np.nanmax(np.abs(P[ok] - Ppred[ok]))) if ok.any() else np.inf
            s = np.sign(P[ok])
            cross = np.where(s[1:] * s[:-1] < 0)[0]
            if len(cross):
                i = cross[0]
                xz = x0s[ok][i] - P[ok][i] * (x0s[ok][i + 1] - x0s[ok][i]) / (P[ok][i + 1] - P[ok][i])
            else:
                xz = np.nan
            in_range = x0s[0] < zero_pred < x0s[-1]
            if in_range:
                good = np.isfinite(xz) and abs(xz - zero_pred) < bar and err_P < 1e-6
            else:
                good = (not np.isfinite(xz)) and err_P < 1e-6
            print("%s dir %+d phase %.3f: zero predicted %+.6f found %s | max |P - analytic| %.1e | %s" % (
                name, d, th0, zero_pred, ("%.6f" % xz) if np.isfinite(xz) else "none", err_P, "ok" if good else "FAIL"))
            if not good:
                fail.append((name, d, th0))
print("RESULT", "all planted cases pass" if not fail else "FAILED %d cases" % len(fail), "(mutate=%s)" % (mut or "none"))
sys.exit(1 if fail else 0)
