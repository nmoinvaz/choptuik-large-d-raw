"""Planted controls of the radius estimators of #1193 E1 (e1lib.est_radius), written before applying them to the real data again.

A. synthetic sequences N_k = rho^-k k^(g-1) (1 + a/k + b/k^2) (1 + noise) with known rho: ds and ls3 must return rho to 3% on
   [K/2, K] for g in {-0.5, 0.5, 1.5, 2.5} and rho in {0.3, 1, 7}. Control: est_mutate=ds_nokcorr (drops the 1/k term of Domb-Sykes)
   must miss rho by more than 5% at K = 24, g = 2.5 (where the 1/k term matters).
B. an oscillating sequence (a conjugate pair of singularities on the circle) is not a case the estimators handle; the windows'
   spread is printed to show how it is flagged. Reported, not asserted.
C. invariance on the real recursion: the centre radius in z does not depend on the z-scale lam, the horizon radius in w not on w_K.
   D 3.7 M 128 (kc 200, ks 250). Control: forget the scale (report rho in scaled units) differs by the factor lam.
Exit 1 if A or C fails or a control does not fire.
"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1193/solver/factored")
import e1lib as L  # noqa: E402
from fseries_s import FactoredS  # noqa: E402

ok = True
rng = np.random.default_rng(1193)
K = 240
k = np.arange(K + 1, dtype=float)
k[0] = 1.0
print("A. synthetic sequences, estimator on [K/2, K], K = %d, relative noise 1e-3" % K)
worst = 0.0
for rho in (0.3, 1.0, 7.0):
    for g in (-0.5, 0.5, 1.5, 2.5):
        N = (1.0 / rho) ** k * k ** (g - 1) * (1 + 0.8 / k + 3.0 / k ** 2) * (1 + 1e-3 * rng.standard_normal(K + 1))
        N = N / N[K // 2]  # keep it representable
        # rescale so that the unit of k is the radius in these units
        e = L.est_radius(N, K // 2)
        err = max(abs(e["ds"] / rho - 1), abs(e["ls3"] / rho - 1))
        worst = max(worst, err)
        print("   rho %-4g g %4.1f: ds %.4g ls3 %.4g (exponent ds %.2f ls3 %.2f) max rel err %.2e" % (rho, g, e["ds"], e["ls3"], e["g_ds"], e["g_ls3"], err))
ok = ok and worst < 0.03
print("   worst %.2e (bar 3e-2): %s" % (worst, "PASS" if worst < 0.03 else "FAIL"))
K2 = 24
k2 = np.arange(K2 + 1, dtype=float)
k2[0] = 1.0
N = k2 ** 1.5 * (1 + 0.8 / k2 + 3.0 / k2 ** 2)
e_ok = L.est_radius(N, K2 // 2)
em = L.est_radius(N, K2 // 2, mutate="ds_nokcorr")
fire = abs(em["ds"] - 1) > 0.05 and abs(e_ok["ds"] - 1) < 0.03
ok = ok and fire
print("   control ds_nokcorr at K = 24, g = 2.5 (the 1/k term matters at short K): ds %.4g, mutated %.4g (error %.1f%%, must exceed 5%%; unmutated %.1f%%): %s" % (
    e_ok["ds"], em["ds"], 100 * abs(em["ds"] - 1), 100 * abs(e_ok["ds"] - 1), "fires" if fire else "DOES NOT FIRE"))
print("   at K = 240 the dropped term is (g-1)/k = 0.6%: the real runs do not depend on it")
print("B. a conjugate pair of singularities at modulus 1 (|cos(0.9 k + 0.3)| k^0.5 + 0.05): the windows' spread flags it")
Nosc = k ** 0.5 * (np.abs(np.cos(0.9 * k + 0.3)) + 0.05)
ws = L.windows(Nosc)
sp = (max(w["ds"] for w in ws) - min(w["ds"] for w in ws)) / np.median([w["ds"] for w in ws])
print("   ds in windows K/3, K/2, 2K/3: %s (relative spread %.2f; the real runs' spreads are in REPORT.md)" % (" ".join("%.3f" % w["ds"] for w in ws), sp))
print("C. invariance of the recursion's radius under the series scale (D 3.7 M 128)")
S = L.load("/home/sprite/w1193/hp/data/lowD_states/highm15_D3.7000_M128.npz")
D, M = S["D"], S["M"]
om = 2 * np.pi / S["Delta"]
rz = {}
for lam in (2e-5, 8e-5, 3e-4):
    fc = FactoredS(D, M, kc=200, zK=lam)
    ce = fc.centre(S["p1"], S["c0"], om, lam=lam)
    r = min(L.windows(L.supnorm(Y))[1]["ds"] for Y in ce["series"]) * lam
    rz[lam] = r
    print("   centre lam %.0e: rho_z %.5e (scaled units %.4f)" % (lam, r, r / lam))
spread = max(rz.values()) / min(rz.values()) - 1
bad = (max(rz) / min(rz)) ** 0 * (max(v / l for l, v in rz.items()) / min(v / l for l, v in rz.items()) - 1)
ok = ok and spread < 0.02 and bad > 10
print("   spread of rho_z over scales %.2e (bar 2e-2); control, rho in scaled units (scale forgotten) spreads by %.1f (must exceed 10): %s" % (
    spread, bad, "PASS" if (spread < 0.02 and bad > 10) else "FAIL"))
rw = {}
for wK in (0.5, 0.3, 0.15):
    fh = FactoredS(D, M, ks=250, zK=1 - wK)
    ho = fh.horizon(2 * S["mh"], om)
    r = min(L.windows(L.supnorm(Y))[1]["ds"] for Y in ho["series"]) * wK
    rw[wK] = r
    print("   horizon wK %.2f: rho_w %.5f" % (wK, r))
spread = max(rw.values()) / min(rw.values()) - 1
ok = ok and spread < 0.05
print("   spread of rho_w over wK %.2e (bar 5e-2): %s" % (spread, "PASS" if spread < 0.05 else "FAIL"))
print("ESTIMATOR CONTROLS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
