"""The forecast of Z_max(7) for #364, written before the M = 7 run. Double precision, a conjecture, not a measurement.

Basis: ../zmax5/forecast_zmax5.py's block model, recalibrated by the measured Z_max(5). At M = 3 and 5 the P -> Phi -> P
loop of the top harmonic sets Z_max (proof/B3_scope.md 7, 8: the |mu| = M block alone is 1.9 % and 0.40 % above the
full Z_max). Its 2 x 2 block of b5_numeric.assemble is [[0, Z/2], [g/(a - sk Z), f Z/(a - 2 sk Z)]], a = sin(kappa)/2,
sk = sin(kappa), whose Perron root is 1 where 1 - f Z/(a - 2 sk Z) = Z g/(2 (a - sk Z)), with g = |d(t G0_M)/dP_M| at
t = 0 and f = |3 + 2 s_M|/2 at each M's parameter point (M = 7: data/A_M2_chart_M7.json's p, not a certified zero).
The forecast is r5 times the block model at M = 7, r5 = measured Z_max(5) over the model at M = 5, per kappa. The
range: r3 (M = 3's calibration) to 1 (the block alone). ln n0(7) is the estimate of b5_numeric.py zmax --ref
(B3_scope.md 7): B7's competition with x_Phi, ||V^-1|| and B7's margin at M = 1's values, the working Z at B(1)'s
fraction of Z_max, mu_+(7) at t = 0. The four-point fits are n0_growth.py's, on the measured ln n0(1, 3, 5) and the
forecast ln n0(7).

    python3 forecast_zmax7.py ../zmax5/zmax_M1.json ../zmax3/zmax_M3.json ../zmax5/zmax_M5.json
"""
import json
import math
import os
import sys

import numpy as np

S = "/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a390e125f74012e4e/solver/proof"
sys.path.insert(0, S)
import n0_growth as NG  # noqa: E402

W_INF = 2 * np.pi / 1.64389375
CENTRES = {1: ["2.5421480475", "0.7769940136"],                                  # b5_numeric.CENTRES
           3: ["2.72647588563088004", "1.01560309485773330", "0.144419478470076894", "0.0110874258881167086"],
           5: ["2.71857918921174241", "0.999228403206567783", "0.149203574911447506", "0.0147190524902513529",
               "0.00840534690576166107", "0.00147034518159157803"],
           7: ["2.71923774123696315", "1.00002556319903343", "0.148980081765815358", "0.0147709109019161642",
               "0.00842441670924801111", "0.00151122567855477607", "0.000474221876922253351",
               "0.000121684325435763527"]}
KAPPAS = (0.2, 0.3, 0.4, 0.6)
REST1, MARGIN1, Z_WORK1 = math.log(1.481 * (39861 + 38849)), 89.75 - 76.942, 0.0085


def t0(M):
    x = [float(v) for v in CENTRES[M]]
    odd = list(range(-M, M + 1, 2))
    even = list(range(-(M + 1), M + 2, 2))
    F = {m: 0j for m in odd}
    F[1], F[-1] = -0.5j * x[0], 0.5j * x[0]
    for i, nu in enumerate(range(3, M + 1, 2)):
        F[nu], F[-nu] = -0.5j * x[2 + 2 * i] + 0.5 * x[3 + 2 * i], 0.5j * x[2 + 2 * i] + 0.5 * x[3 + 2 * i]
    w = x[1] * W_INF

    def prod(f, g, keep):
        out = {k: 0j for k in keep}
        for i, a in f.items():
            for j, b in g.items():
                if i + j in out:
                    out[i + j] += a * b
        return out

    P = {m: 2 * F[m] for m in odd}
    E0 = {k: v / 2 for k, v in prod(P, P, even).items()}
    F2 = prod(F, F, even)
    n = len(odd)
    B, G = np.zeros((n, n), complex), np.zeros((n, n), complex)
    for c, nu in enumerate(odd):
        dP = {m: (1.0 if m == nu else 0.0) for m in odd}
        t1, t2, t3 = prod(E0, dP, odd), prod(prod(P, dP, even), P, odd), prod(F2, dP, odd)
        for r, mu in enumerate(odd):
            s = 1j * mu * w
            B[r, c] = (t1[mu] + t2[mu] - (2 + s) * (1 + s) * dP[mu]) / 2
            G[r, c] = t3[mu] - (1.5 + s) * dP[mu]
    aB = np.abs(B)
    g, f = aB[-1, -1], abs(3 + 2j * M * w) / 2
    return dict(w=w, g=g, f=f, f_share=f / (f + g / 2), mu_plus=float(max(np.linalg.eigvals(G).real)))


def zblock(g, f, kap):
    a, sk = math.sin(kap) / 2, math.sin(kap)
    h = lambda Z: 1 - f * Z / (a - 2 * sk * Z) - Z * g / (2 * (a - sk * Z))
    lo, hi = 1e-8, a / (2 * sk) * (1 - 1e-12)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h(mid) > 0 else (lo, mid)
    return lo


def chain(u, mu):
    return 1 / (2 * u) + (1 - mu) * math.log(u) + REST1 + MARGIN1


c = {M: t0(M) for M in (1, 3, 5, 7)}
for M, d in c.items():
    print(f"M = {M}: omega = {d['w']:.6f}; t = 0: g = {d['g']:.3f}, f = |3 + 2 s_M|/2 = {d['f']:.3f}, "
          f"f's share f/(f + g/2) = {d['f_share']:.4f}, mu_+ = {d['mu_plus']:.5f}")
print("coefficient ratios M = 7 over M = 5: " + ", ".join(f"{k} {c[7][k] / c[5][k]:.4f}" for k in ("g", "f")))
meas = {M: json.load(open(p)) for M, p in zip((1, 3, 5), sys.argv[1:4])}
out = {}
for kap in KAPPAS:
    zb = {M: zblock(c[M]["g"], c[M]["f"], kap) for M in (1, 3, 5, 7)}
    zm = {M: meas[M]["kappa"][str(kap)]["zlo"] for M in (1, 3, 5)}
    r = {M: zm[M] / zb[M] for M in (1, 3, 5)}
    z7, z7lo, z7hi = r[5] * zb[7], r[3] * zb[7], zb[7]
    q = zm[5] / z7
    row = dict(block={str(M): v for M, v in zb.items()}, r={str(M): v for M, v in r.items()}, z7=z7,
               z7_range=[z7lo, z7hi], factor=q, factor_range=[zm[5] / z7hi, zm[5] / z7lo])
    print(f"kappa = {kap}: block model Z = " + ", ".join(f"{zb[M]:.6g}" for M in (1, 3, 5, 7)) + " (M = 1, 3, 5, 7); "
          f"calibration measured/model r1 = {r[1]:.4f}, r3 = {r[3]:.4f}, r5 = {r[5]:.4f}; forecast Z_max(7) = "
          f"{z7:.6g} (range {z7lo:.6g} to {z7hi:.6g}), factor Z_max(5)/Z_max(7) = {q:.4f} (range {zm[5] / z7hi:.4f} "
          f"to {zm[5] / z7lo:.4f})")
    if kap == 0.3:
        ln = {M: meas[M]["vs_M1"]["0.3"]["ln_n0_frac"] for M in (1, 3, 5)}
        for tag, zz in (("forecast", z7), ("range low", z7lo), ("range high", z7hi)):
            zwk = zz * Z_WORK1 / zm[1]
            u = zwk * math.cos(kap)
            l7 = chain(u, c[7]["mu_plus"])
            Ms, ys = [1, 3, 5, 7], [ln[1], ln[3], ln[5], l7]
            fm = NG.fit_mp(Ms, ys)
            e3 = NG.exponent3(Ms[1:], ys[1:])
            a2, b2, res2 = NG.fit_m2(Ms, ys)
            row[tag] = dict(z_work=zwk, u=u, ln_n0=l7, p_lsq=fm[2], p_357=e3[2], m2=[a2, b2], m2_res=res2)
            print(f"   {tag}: working Z = {zwk:.6g}, u* = {u:.6g}, 1/(2u*) = {1 / (2 * u):.1f}, ln n0(7) ~ {l7:.1f} "
                  f"(mu_+ = {c[7]['mu_plus']:.5f}); with ln n0 = {ln[1]:.2f}, {ln[3]:.2f}, {ln[5]:.2f}: "
                  f"least-squares a + b M^p p = {fm[2]:.4f}, through M = 3, 5, 7 p = {e3[2]:.4f}, a + b M^2 "
                  f"a = {a2:.2f}, b = {b2:.3f}, residuals " + ", ".join(f"{v:+.2f}" for v in res2))
        fit3 = NG.fit_m2([1, 3, 5], [ln[1], ln[3], ln[5]])
        e3 = NG.exponent3([1, 3, 5], [ln[1], ln[3], ln[5]])
        row["extrapolations"] = dict(m2=fit3[0] + fit3[1] * 49, mp3=e3[0] + e3[1] * 7 ** e3[2])
        print(f"   extrapolations of the three measured ln n0: a + b M^2 at M = 7 {fit3[0] + fit3[1] * 49:.1f}, "
              f"a + b M^p (p = {e3[2]:.4f}) at M = 7 {e3[0] + e3[1] * 7 ** e3[2]:.1f}")
    out[str(kap)] = row
json.dump(dict(coeffs={str(M): d for M, d in c.items()}, kappa=out), open("forecast_zmax7.json", "w"), indent=1)
