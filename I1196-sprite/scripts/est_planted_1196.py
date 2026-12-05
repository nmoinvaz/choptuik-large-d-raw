"""Planted control for the direction/radius estimators of #1196 (prony2, sign_fraction, hankel_seq), on synthetic series with known singularities.
Bars written before the run: R within 3% (algebraic prefactor k^(g-1) biases a two-term fit by O(g/K)), phi within 0.05 rad, sign fraction within 0.03 of phi/pi.
Controls: sign=-1 (a -> -a, mirrors phi to pi - phi) must be caught for phi away from pi/2; 'last' (the plain last one-step ratio) must scatter > 5% for a pair.
Case C: columns with different singularities (R_j in 1..3, phi_j), the pooled fit must return the nearest one."""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import analysis as An  # noqa: E402
import disc as Dc  # noqa: E402

rng = np.random.default_rng(7)
K = 300
k = np.arange(K + 1, dtype=float)
bad = 0


def series(R, phi, g, ncol=24, noise=1e-3, psi=None):
    out = np.zeros((K + 1, ncol))
    for j in range(ncol):
        ps = rng.uniform(0, 2 * np.pi) if psi is None else psi
        amp = rng.uniform(0.5, 2.0)
        kk = np.maximum(k, 1.0)
        y = amp * kk ** (g - 1) * (1 + 0.8 / kk) * R ** -k * np.cos(k * phi + ps) if phi not in (0.0, np.pi) else amp * kk ** (g - 1) * (1 + 0.8 / kk) * (R ** -k) * (np.cos(phi) ** k)
        out[:, j] = y * (1 + noise * rng.standard_normal(K + 1))
    return out


print("A. one singularity pair (or real), pooled two-term fit on [K/2, K], K = 300")
worstR = worstphi = worstsf = 0.0
for R in (0.3, 1.0, 7.0):
    for phi in (0.0, 1.0, np.pi / 2, 2.2, np.pi):
        for g in (-0.5, 1.5):
            Y = series(R, phi, g) * R ** np.arange(0, 1)[0]
            # scaled so that the radius estimate is O(1): divide each order by (1/R)^k
            q = Dc.prony2(Y * (R ** k)[:, None] if False else Y, K // 2, K)
            eR = abs(q["R"] / R - 1)
            ephi = abs(q["phi"] - phi) if q["kind"] == "pair" else min(abs(phi - 0.0), abs(phi - np.pi)) if phi in (0.0, np.pi) else 9
            sf, _ = Dc.sign_fraction(Y, K // 2, K)
            esf = abs(sf - phi / np.pi)
            worstR, worstphi, worstsf = max(worstR, eR), max(worstphi, ephi if phi not in (0.0, np.pi) else 0.0), max(worstsf, esf)
            tag = ""
            if eR > 3e-2 or (phi not in (0.0, np.pi) and ephi > 0.05) or esf > 0.03:
                tag = "  <-- misses a bar"
                bad += 1
            print("  R %-4g phi %.3f g %+.1f: R_est %.4f (%.1e) phi_est %.3f kind %s sign frac %.3f (expect %.3f)%s" % (R, phi, g, q["R"], eR, q["phi"], q["kind"], sf, phi / np.pi, tag))
print("  worst: R %.1e (bar 3e-2), phi %.1e (bar 0.05), sign fraction %.1e (bar 0.03)" % (worstR, worstphi, worstsf))

print("B. controls")
Y = series(1.0, 1.0, 0.5)
q0, q1 = Dc.prony2(Y, K // 2, K), Dc.prony2(Y, K // 2, K, sign=-1.0)
print("  phi = 1.0: estimator %.3f, mutated (a -> -a) %.3f (pi - phi = %.3f): %s" % (q0["phi"], q1["phi"], np.pi - 1.0, "caught" if abs(q1["phi"] - 1.0) > 0.05 else "NOT CAUGHT"))
bad += 0 if abs(q1["phi"] - 1.0) > 0.05 else 1
Nk = np.max(np.abs(Y), axis=1)
lastratio = Nk[K - 20:K + 1][1:] / Nk[K - 20:K + 1][:-1]
spread = (lastratio.max() - lastratio.min()) / np.median(lastratio)
print("  last one-step ratio of the sup norm over the last 20 orders spreads by %.0f%% (must exceed 5%% for a pair): %s" % (100 * spread, "caught" if spread > 0.05 else "NOT CAUGHT"))
bad += 0 if spread > 0.05 else 1

print("C. columns with different singularities; the pooled fit must return the nearest")
cols = []
Rj = [1.0, 1.4, 2.0, 3.0]
phij = [1.2, 1.9, 0.6, 2.4]
for R, phi in zip(Rj, phij):
    cols.append(series(R, phi, 1.0, ncol=6))
Y = np.hstack(cols)
q = Dc.prony2(Y, K // 2, K)
print("  true nearest R 1.0 phi 1.2 -> estimator R %.4f phi %.3f: %s" % (q["R"], q["phi"], "ok" if abs(q["R"] - 1.0) < 3e-2 and abs(q["phi"] - 1.2) < 0.05 else "MISS"))
bad += 0 if abs(q["R"] - 1.0) < 3e-2 and abs(q["phi"] - 1.2) < 0.05 else 1

print("D. the Hankel envelope (phase-free) on a pair: Domb-Sykes on it vs on the sup norm, windows K/3, K/2, 2K/3")
Yp = [series(1.0, 1.1, 1.0, ncol=24)] * 4
Nh = An.hankel_seq([Y_ for Y_ in Yp])
Ns = np.max(np.abs(Yp[0]), axis=1)
wh = [w["ds"] for w in Dc.L.windows(Nh)]
ws = [w["ds"] for w in Dc.L.windows(Ns)]
print("  Hankel DS windows %s (spread %.1e); sup-norm DS windows %s (spread %.1e)" % (["%.4f" % w for w in wh], (max(wh) - min(wh)) / np.median(wh), ["%.4f" % w for w in ws], (max(ws) - min(ws)) / np.median(ws)))
ok = (max(wh) - min(wh)) / np.median(wh) < 3e-2 and abs(np.median(wh) - 1.0) < 3e-2
print("  Hankel envelope within 3%% of the true radius with windows spread < 3%%: %s" % ("ok" if ok else "MISS"))
bad += 0 if ok else 1
print("ESTIMATOR CONTROLS %s" % ("PASS" if bad == 0 else "FAIL (%d)" % bad))
sys.exit(1 if bad else 0)
