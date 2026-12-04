"""exploration of the planted problems for the double-double path: conditions and errors, against mpmath at 60 digits"""
import sys
import time

import mpmath as mp
import numpy as np

sys.path.insert(0, "D:/choptuik-i1167/solver/proof")
import la

mp.mp.dps = 60


def mpm(a):
    return mp.matrix([[mp.mpf(float(x)) for x in row] for row in np.atleast_2d(a)])


def hilbert(n):
    return np.array([[1.0 / (i + j + 1) for j in range(n)] for i in range(n)])


def vander01(m, n):
    t = np.linspace(0.0, 1.0, m)
    return np.vander(t, n, increasing=True)


def relerr(x, ref):
    return float(max(abs(mp.mpf(float(xi)) - ri) for xi, ri in zip(x, ref)) / max(abs(r) for r in ref))


print("Hilbert solve, b = ones")
for n in (8, 10, 11, 12, 13):
    H = hilbert(n)
    b = np.ones(n)
    Hm = mpm(H)
    ref = mp.lu_solve(Hm, mp.matrix([1] * n))
    c1 = float(mp.norm(Hm, 1) * mp.norm(Hm ** -1, 1))
    t0 = time.time()
    x = la.dd_solve(H, b, rtol=1.0)
    t1 = time.time() - t0
    xi = la.dd_inv(H, rtol=1.0) @ b
    print(f"n={n:2d} cond1 {c1:.2e}  dd_solve {relerr(x, ref):.1e}  numpy solve {relerr(np.linalg.solve(H, b), ref):.1e}  "
          f"numpy inv {relerr(np.linalg.inv(H) @ b, ref):.1e}  ({t1 * 1e3:.0f} ms)")

print("Vandermonde least squares, m = 40 equispaced points in [0, 1], b = exp(t)")
for n in (12, 14, 16, 18, 20, 22):
    A = vander01(40, n)
    t = np.linspace(0.0, 1.0, 40)
    b = np.exp(t)
    Am = mpm(A)
    sv = mp.svd_r(Am, compute_uv=False)
    cond2 = float(sv[0] / sv[n - 1])
    ref, _ = mp.qr_solve(Am, mp.matrix([mp.mpf(float(v)) for v in b]))
    t0 = time.time()
    f = la.lstsq(A, b, rtol=1.0)
    t1 = time.time() - t0
    xn = np.linalg.lstsq(A, b, rcond=None)[0]
    pf = np.polyfit(t, b, n - 1)[::-1]
    print(f"n={n:2d} cond2 {cond2:.2e}  cond1(R) {f.cond:.2e}  lstsq dd {relerr(f.x, ref):.1e}  numpy lstsq {relerr(xn, ref):.1e}  "
          f"np.polyfit {relerr(pf, ref):.1e}  steps {f.steps}  ({t1 * 1e3:.0f} ms)")

print("eigh of Hilbert(8)")
H = hilbert(8)
w_ref = mp.eigsy(mpm(H), eigvals_only=True)
r = la.eigh(H, rtol=1.0)
wn = np.linalg.eigvalsh(H)
print("dd  ", [f"{float(abs(mp.mpf(float(a)) - b) / b):.1e}" for a, b in zip(r.w, w_ref)], "bound", r.bound)
print("numpy", [f"{float(abs(mp.mpf(float(a)) - b) / b):.1e}" for a, b in zip(wn, w_ref)])
