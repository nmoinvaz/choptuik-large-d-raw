"""Is the disc's nearest singularity an arithmetic floor? The same recursion as disc.coeffs in mpmath (dps digits), with the collocation matrix
D built in mpmath, the stored node read exactly (hi + lo) and omega from the stored Delta (hi + lo). R M omega / g, if it is the amplified rounding floor
(~ ln(1/eps)), roughly doubles from float64 (eps 1e-16) to 50 digits; if it is structural it does not move.
usage: mp_disc.py STATE.npz X_A K DPS OUT.json   (small M only: cost ~ K^2 M)"""
import json
import sys
import time

import numpy as np
from mpmath import mp, mpf

sys.path.insert(0, "/home/sprite/out1196/scripts")
import disc as Dc  # noqa: E402

path, xa, K, dps, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
mp.dps = dps
z = np.load(path, allow_pickle=False)
meta = json.loads(str(z["meta"]))
M = meta["M"]
D = meta["D"]
b = [i for i, x in enumerate(meta["nodes"]) if abs(x - xa) < 1e-12][0]
o = 2 * M + 4 * M * b
tomp = lambda zh, zl: np.array([mpf(float(u)) + mpf(float(v)) for u, v in zip(zh, zl)], dtype=object)  # noqa: E731
nd = {q: tomp(z["zh"][o + i * M:o + (i + 1) * M], z["zl"][o + i * M:o + (i + 1) * M]) for i, q in enumerate("pmac")}
Delta = mpf(float(z["zh"][-1])) + mpf(float(z["zl"][-1]))
om = 2 * mp.pi / Delta
n = mpf(float(D)) - 2
n1, nh = n - 1, n / 2
N = 2 * M
Dm = np.empty((M, M), dtype=object)
for i in range(M):
    for j in range(M):
        v = mpf(0)
        for jj, sg in ((j, 1), (j + M, -1)):
            if jj != i:
                v += sg * mpf(1) / 2 * (-1) ** (i - jj) / mp.tan((i - jj) * mp.pi / N)
        Dm[i, j] = v
x0 = mpf(xa)
lam = mpf(sys.argv[6]) if len(sys.argv) > 6 else mpf("1e-2")
zer = lambda: np.array([[mpf(0)] * M for _ in range(K + 2)], dtype=object)  # noqa: E731
p, m, a, c = zer(), zer(), zer(), zer()
p[0], m[0], a[0], c[0] = nd["p"], nd["m"], nd["a"], nd["c"]
a2, q2, g, h, pth, mth, ww, vv = (zer() for _ in range(8))


def cs(A, B, k, lo=0):
    if k < lo:
        return np.array([mpf(0)] * M, dtype=object)
    return np.sum(A[lo:k + 1] * B[k - np.arange(lo, k + 1)], axis=0)


t0 = time.time()
for k in range(K):
    a2[k] = cs(a, a, k)
    q2[k] = cs(p, p, k) + cs(m, m, k)
    g[k] = (cs(c, a2, k) - c[k]) * n1
    h[k] = cs(a, q2, k) + (a[k] - cs(a, a2, k)) * n1
    pth[k] = om * Dm.dot(p[k])
    mth[k] = om * Dm.dot(m[k])
    xp = x0 * pth[k] + (lam * pth[k - 1] if k > 0 else 0)
    xm = x0 * mth[k] + (lam * mth[k - 1] if k > 0 else 0)
    cp, cm = cs(c, p, k), cs(c, m, k)
    cpm = cp + cm
    rp = ((cs(g, p, k) - xp) - cp) + nh * cpm
    rm = ((cm - xm) - cs(g, m, k)) - nh * cpm
    r = lam / x0 / (k + 1)
    c[k + 1] = (g[k] - k * c[k]) * r
    a[k + 1] = (h[k] * mpf(1) / 2 - k * a[k]) * r
    xc = x0 * c[k] + (lam * c[k - 1] if k > 0 else 0)
    x2 = (x0 * x0, 2 * x0 * lam, lam * lam)
    ww[k] = (x2[k] if k <= 2 else 0) - xc
    vv[k] = (x2[k] if k <= 2 else 0) + xc
    if k >= 1:
        idx = np.arange(1, k + 1)
        wts = np.array([mpf(int(u)) for u in (k + 1 - idx)], dtype=object)[:, None]
        sp = np.sum(wts * ww[idx] * p[k + 1 - idx], axis=0)
        sm = np.sum(wts * vv[idx] * m[k + 1 - idx], axis=0)
    else:
        sp = sm = 0
    p[k + 1] = (lam * rp - sp) / (ww[0] * (k + 1))
    m[k + 1] = (lam * rm - sm) / (vv[0] * (k + 1))
    if k % 25 == 0:
        print("order", k, "%.0fs" % (time.time() - t0), flush=True)
fl = lambda A: np.array([[float(u) for u in row] for row in A[:K + 1]])  # noqa: E731
P = [fl(p), fl(m), fl(a), fl(c)]
gap = float(min(c[0]) - x0)
res = {}
for nm, Y in zip("pmac", P):
    q = Dc.prony2(Y, K // 2, K)
    res[nm] = dict(R=q["R"] * float(lam), phi=q["phi"])
# the same in float64 with the float64 D and float64 data, same K and lam
S = dict(x=xa, **{q: np.array([float(u) for u in nd[q]]) for q in "pmac"})
P64 = Dc.coeffs(D, float(Delta), S, K, float(lam))
res64 = {}
for nm, Y in zip("pmac", P64):
    q = Dc.prony2(Y, K // 2, K)
    res64[nm] = dict(R=q["R"] * float(lam), phi=q["phi"])
omf = float(om)
print("gap", gap, "M", M, "dps", dps)
for nm in "pmac":
    print(nm, "R mp %.5e (phi %.3f)  R f64 %.5e (phi %.3f)   R M om/g: mp %.2f f64 %.2f" % (res[nm]["R"], res[nm]["phi"], res64[nm]["R"], res64[nm]["phi"], res[nm]["R"] * M * omf / gap, res64[nm]["R"] * M * omf / gap))
Nmp = {nm: [float(v) for v in np.max(np.abs(Y), axis=1)] for nm, Y in zip("pmac", P)}
N64 = {nm: [float(v) for v in np.max(np.abs(Y), axis=1)] for nm, Y in zip("pmac", P64)}
# relative difference of the two coefficient arrays, per order (sup over theta, max over fields)
rel = [max(float(np.max(np.abs(P[i][k] - P64[i][k])) / max(np.max(np.abs(P[i][k])), 1e-300)) for i in range(4)) for k in range(K + 1)]
json.dump(dict(path=path, xa=xa, K=K, dps=dps, M=M, gap=gap, omega=omf, lam=float(lam), mp=res, f64=res64, N_mp=Nmp, N_f64=N64, rel_diff=rel), open(out, "w"), indent=1)
