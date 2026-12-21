"""The forecast of Z_max(5) for #364, written before the M = 5 run. Double precision, a conjecture, not a measurement.

Basis: at M = 3 the P -> Phi -> P loop of the top harmonic sets Z_max (proof/B3_scope.md 7: the |mu| = M block alone is
1.9 % above the full Z_max). Its 2 x 2 block of b5_numeric.assemble is [[0, Z/2], [g/(a - sk Z), f Z/(a - 2 sk Z)]],
a = sin(kappa)/2, sk = sin(kappa), whose Perron root is 1 where 1 - f Z/(a - 2 sk Z) = Z g/(2 (a - sk Z)). Here
g = |d(t G0_M)/dP_M| at t = 0 (the closed form of I364-mac/desk/coeffs_t0.py, at each M's parameter point) and
f = |3 + 2 s_M|/2, s_M = i M omega (the -(D2 + D)/(2z) part of dG0/dPhi; 3.327 against the sampled 3.521 at M = 1,
11.74 against 11.92 at M = 3). The block model is calibrated per kappa by the measured Z_max(3) (r3 = measured/model);
the forecast is r3 times the model at M = 5. The range: r1 (M = 1's calibration) to 1 (the block alone; for a
nonnegative L the Perron root of a principal block is at most the full one's, so the block bounds Z_max from above if
the sampled coefficients equal the t = 0 ones). ln n0(5) is the estimate of b5_numeric.py zmax --ref (B3_scope.md 7):
B7's competition with x_Phi, ||V^-1|| and B7's margin at M = 1's values, the working Z at B(1)'s fraction of Z_max.

    python3 forecast_zmax5.py ../zmax3/zmax_M1.json ../zmax3/zmax_M3.json
"""
import json
import math
import sys

import numpy as np

W_INF = 2 * np.pi / 1.64389375
CENTRES = {1: ["2.5421480475", "0.7769940136"],                                  # A(1)'s zero (b5_numeric.CENTRES)
           3: ["2.72647588563088004", "1.01560309485773330", "0.144419478470076894", "0.0110874258881167086"],
           5: ["2.71857918921174241", "0.999228403206567783", "0.149203574911447506", "0.0147190524902513529",
               "0.00840534690576166107", "0.00147034518159157803"]}            # A(5)'s p^, data/A_M2_chart_M5.json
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
    return dict(w=w, g=aB[-1, -1], f=abs(3 + 2j * M * w) / 2, perron=max(abs(np.linalg.eigvals(aB))),
                largest=aB.max(), l32=max(abs(3 + 2j * m * w) for m in odd), mu_plus=float(max(np.linalg.eigvals(G).real)))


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


c = {M: t0(M) for M in (1, 3, 5)}
for M, d in c.items():
    print(f"M = {M}: omega = {d['w']:.6f}; t = 0: mu = M diagonal g = {d['g']:.3f}, f = |3 + 2 s_M|/2 = {d['f']:.3f}, "
          f"Perron root of |d(tG0)/dP| {d['perron']:.3f}, largest entry {d['largest']:.3f}, max |3 + 2 s_mu| {d['l32']:.3f}, "
          f"mu_+ = {d['mu_plus']:.5f}")
print("coefficient ratios M = 5 over M = 3: " + ", ".join(f"{k} {c[5][k] / c[3][k]:.3f}" for k in ("g", "f", "perron", "largest", "l32")))
meas = {1: json.load(open(sys.argv[1])), 3: json.load(open(sys.argv[2]))}
out = {}
for kap in KAPPAS:
    zb = {M: zblock(c[M]["g"], c[M]["f"], kap) for M in (1, 3, 5)}
    zm = {M: meas[M]["kappa"][str(kap)]["zlo"] for M in (1, 3)}
    r1, r3 = zm[1] / zb[1], zm[3] / zb[3]
    z5, z5lo, z5hi = r3 * zb[5], min(r1, r3) * zb[5], zb[5]
    q = zm[3] / z5
    zw = z5 * Z_WORK1 / meas[1]["kappa"]["0.3"]["zlo"] if kap == 0.3 else None
    row = dict(block={str(M): v for M, v in zb.items()}, r1=r1, r3=r3, z5=z5, z5_range=[z5lo, z5hi], factor=q,
               factor_range=[zm[3] / z5hi, zm[3] / z5lo])
    print(f"kappa = {kap}: block model Z = {zb[1]:.6g}, {zb[3]:.6g}, {zb[5]:.6g} (M = 1, 3, 5); calibration measured/model "
          f"r1 = {r1:.4f}, r3 = {r3:.4f}; forecast Z_max(5) = {z5:.6g} (range {z5lo:.6g} to {z5hi:.6g}), "
          f"factor Z_max(3)/Z_max(5) = {q:.3f} (range {zm[3] / z5hi:.3f} to {zm[3] / z5lo:.3f})")
    if zw:
        for tag, zz in (("forecast", z5), ("range low", z5lo), ("range high", z5hi)):
            zwk = zz * Z_WORK1 / zm[1]
            u = zwk * math.cos(kap)
            ln = chain(u, c[5]["mu_plus"])
            row[f"ln_n0_{tag}"] = ln
            print(f"   {tag}: working Z = {zwk:.6g}, u* = {u:.6g}, 1/(2u*) = {1 / (2 * u):.1f}, "
                  f"ln n0(5) ~ {ln:.1f} (mu_+ = {c[5]['mu_plus']:.5f})")
    out[str(kap)] = row
cov = 0.0064 * math.sin(math.pi / 4 - 0.3)
print(f"lemma S(5)'s certified coverage at kappa = 0.3 (R+ = 0.0064 over the real box x^ +- 1e-6, A_lemmas_M.md): "
      f"R+ sin(pi/4 - kappa) = {cov:.5f}")
json.dump(dict(coeffs={str(M): d for M, d in c.items()}, kappa=out, coverage5_k03=cov),
          open("forecast_zmax5.json", "w"), indent=1)
