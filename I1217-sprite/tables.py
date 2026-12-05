import sys, json
import numpy as np
from scipy.special import iv as besseli
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L
R = "/home/sprite/raw1217/"
# --- H1: convergence of the centre series at x0
d = json.load(open("e1_series.json"))
print("H1: per-order ratio rho_k = (T_(k+8)/T_k)^(1/8) at x0 from the f64 terms, and layout error at K = 24, 40")
print(f"{'state':18s} {'min c0':>9s} {'rho(16->24)':>11s} {'rho(24->32)':>11s} {'rho(32->40)':>11s} {'layout K24':>10s} {'layout K40':>10s}")
for r in d:
    T = r["T_k"]
    f = lambda a, b: (T[str(b)] / T[str(a)]) ** (1.0 / (b - a)) if T[str(a)] > 0 else float('nan')
    print(f"{r['label']:18s} {r['min_c0']:9.4e} {f(16,24):11.3f} {f(24,32):11.3f} {f(32,40):11.3f} {max(r['layout_K24']):10.1e} {max(r['layout_K40']):10.1e}")
# --- H3: the tilt's harmonics
print("\nH3: tilt h' = A (phi - <phi>), phi = exp(kappa (cos 2(theta - theta_v) - 1)); harmonic 2j weight of h' = 2 A exp(-kappa) I_j(kappa), of h = that / (2j)")
for A in (1.45e-3, 2.5e-3):
    kap = 5.5
    print(f" A {A:g}, kappa {kap}: " + ", ".join(f"k{2*j}: h' {2*A*np.exp(-kap)*besseli(j,kap):.2e} h {2*A*np.exp(-kap)*besseli(j,kap)/(2*j):.2e}" for j in (1,2,3,4,6,8,12)))
# --- centre data: per-harmonic change with D across the converged M320 states
print("\ncentre data along the family (M 320, converged states): amplitude of harmonic k of p1 and c0, and the finite-difference rate in D")
names = [("3.0425","pilot_D3.0425_M320"),("3.0400","p5s_D3.0400_M320"),("3.03875","p5x_D3.038750_M320"),("3.0350","p5x_D3.0350_M320"),("3.0325","p5x_D3.0325_M320"),("3.0310","p5x_D3.0310_M320")]
Ss = [L.load(R + "I1153-dh610/pilot/" + f + ".npz") for _, f in names]
hp1 = [L.harmonics(S["p1"], "odd") for S in Ss]; hc0 = [L.harmonics(S["c0"], "even") for S in Ss]
amp = lambda h, k: np.hypot(h[(k, "cos")], h[(k, "sin")])
print("D       " + " ".join(f"p1k{k:<3d}" for k in (1,3,5,7,15,41)) + "  " + " ".join(f"c0k{k:<3d}" for k in (0,2,4,8,16)))
for (nm, _), a, b in zip(names, hp1, hc0):
    print(f"{nm:8s}" + " ".join(f"{amp(a,k):8.2f}" for k in (1,3,5,7,15,41)) + "  " + " ".join(f"{amp(b,k):8.4f}" for k in (0,2,4,8,16)))
Ds = np.array([S["D"] for S in Ss])
print("rate |d amp / dD| between 3.0325 and 3.0310 vs 3.0425 and 3.0400 (ratio):")
for k in (1,3,5,7,15,41):
    r1 = abs(amp(hp1[5],k) - amp(hp1[4],k)) / (Ds[4] - Ds[5]); r0 = abs(amp(hp1[0],k) - amp(hp1[1],k)) / (Ds[0] - Ds[1])
    print(f"  p1 k{k}: {r0:.3g} -> {r1:.3g}  ({r1/r0:.2f}x)", end=";")
print()
print("Delta (stored): ", ", ".join(f"{S['D']:.5f}: {S['Delta']:.9f}" for S in Ss))
