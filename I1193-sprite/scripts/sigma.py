"""sigma, the SSH exponent, per odd harmonic j on stored states (#1193, item 3).

sigma_j = (n/2 - 1 + gbar - i j omega) / (1 - gbar),  gbar = < (n-1)(a_h^2 - 1) >_theta   (notes/LARGE_D_BASICS.md section 2)
A_k = omega D_theta + diag(k (1 - g) - (n/2 - 1 + g)) is the matrix the horizon recursion inverts at order k (fseries_s.py).
Its eigenvalues are <a_k> + i omega j (Floquet, first order operator, j odd); the columns below test that on the stored g(theta):
smin = smallest singular value of A_k at k = 1..8, against the Floquet value min_j |<a_k> + i omega j|.
usage: sigma.py OUT.csv STATE.npz ...
"""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1193/solver/factored")
import e1lib as L  # noqa: E402
from fseries import dmat_odd  # noqa: E402

out = sys.argv[1]
rows = []
for path in sys.argv[2:]:
    S = L.load(path)
    D, M = S["D"], S["M"]
    n = D - 2.0
    om = 2 * np.pi / S["Delta"]
    g = (n - 1) * (S["ah"] ** 2 - 1)
    gb = float(np.mean(g))
    resig = (n / 2 - 1 + gb) / (1 - gb)
    sig = {j: complex(resig, -j * om / (1 - gb)) for j in (1, 3, 5, 7)}
    Dm = dmat_odd(M)
    worst_ratio = 0.0
    smin_k = {}
    for k in range(0, 9):
        a = k * (1 - g) - (n / 2 - 1 + g)
        A = om * Dm + np.diag(a)
        sv = np.linalg.svd(A, compute_uv=False)
        flo = np.sqrt(np.mean(a) ** 2 + om ** 2)  # j = +-1: the smallest |<a_k> + i omega j|
        smin_k[k] = (float(sv.min()), float(flo))
    kn = int(round(resig))
    rows.append(dict(D=D, M=M, Delta=float(S["Delta"]), omega=float(om), gbar=gb, g_min=float(g.min()), g_max=float(g.max()), reSigma=resig,
                     sigma={j: (s.real, s.imag) for j, s in sig.items()}, nearest_int=kn, dist_int=abs(resig - kn), smin_k=smin_k,
                     path=path.split("/")[-1]))
rows.sort(key=lambda r: -r["D"])
with open(out, "w") as f:
    f.write("D,M,Delta,omega,gbar,g_min,g_max,Re_sigma,Im_sigma_j1,Im_sigma_j3,Im_sigma_j5,Im_sigma_j7,nearest_int,dist_to_int,smin_A_k0..8,floquet_min_k0..8\n")
    for r in rows:
        f.write("%.6f,%d,%.12f,%.6f,%.6f,%.6f,%.6f,%.6f,%.5f,%.5f,%.5f,%.5f,%d,%.5f,%s,%s\n" % (
            r["D"], r["M"], r["Delta"], r["omega"], r["gbar"], r["g_min"], r["g_max"], r["reSigma"], r["sigma"][1][1], r["sigma"][3][1], r["sigma"][5][1], r["sigma"][7][1],
            r["nearest_int"], r["dist_int"], " ".join("%.4f" % r["smin_k"][k][0] for k in range(9)), " ".join("%.4f" % r["smin_k"][k][1] for k in range(9))))
print("%-8s %4s %7s %7s %9s %8s | %8s %8s %8s | %s" % ("D", "M", "omega", "gbar", "Re sigma", "to int", "Im s1", "Im s3", "Im s5", "min_k smin(A_k) / Floquet min  (k=0..8: worst ratio)"))
for r in rows:
    ratios = [r["smin_k"][k][0] / r["smin_k"][k][1] for k in range(9)]
    print("%-8.5f %4d %7.4f %7.4f %9.5f %8.5f | %8.4f %8.4f %8.4f | smin(A_k) %.3f..%.3f, Floquet %.3f..%.3f, ratio %.4f..%.4f" % (
        r["D"], r["M"], r["omega"], r["gbar"], r["reSigma"], r["dist_int"], r["sigma"][1][1], r["sigma"][3][1], r["sigma"][5][1],
        min(r["smin_k"][k][0] for k in range(9)), max(r["smin_k"][k][0] for k in range(9)), min(r["smin_k"][k][1] for k in range(9)),
        max(r["smin_k"][k][1] for k in range(9)), min(ratios), max(ratios)))
