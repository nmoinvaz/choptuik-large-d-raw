# flat toy: Chebyshev on [0, 1 - uL] + Taylor element (regular horizon series, K terms) on [1 - uL, 1]
import numpy as np, scipy.linalg as sl
from toylib import cheb
def ops(N, K, uL, n, l, kw):
    L = l * (l + n - 1); x0, D0 = cheb(N); xN = 1 - uL; x = x0 * xN; D = D0 / xN
    I = np.eye(N + 1); Z = 0 * I; X = np.diag(x); nc = 3 * (N + 1); nt = 3 * (K + 1)
    A = np.zeros((nc + nt, nc + nt), complex); B = np.zeros_like(A)
    A[:nc, :nc] = np.block([[X @ (X - I) @ D + I - n / 2 * I + 1j * kw * X, -n / 2 * I, L * I],
                            [n / 2 * I, X @ (X + I) @ D - I + n / 2 * I + 1j * kw * X, -L * I],
                            [-I / 2, -I / 2, X @ D]])
    B[:nc, :nc] = -np.block([[X, Z, Z], [Z, X, Z], [Z, Z, Z]])
    A[2 * (N + 1)] = 0; A[2 * (N + 1), :nc] = np.concatenate([D[0], -D[0], 0 * D[0]]); B[2 * (N + 1)] = 0
    P = lambda j: nc + j; M = lambda j: nc + (K + 1) + j; Q = lambda j: nc + 2 * (K + 1) + j
    # p's row at x_N is replaced by continuity of p; m and psi continuity rows are appended with the Taylor rows
    r = N
    A[r] = 0; B[r] = 0; A[r, N] = 1.0
    for j in range(K + 1): A[r, P(j)] -= 1.0
    rows = []
    def newrow():
        rows.append(np.zeros(nc + nt, complex)), rows.append(np.zeros(nc + nt, complex)); return rows[-2], rows[-1]
    for j in range(K + 1):                       # p, order j
        a, b = newrow(); s = 1j * kw
        a[P(j)] += j + s + 1 - n / 2; b[P(j)] -= 1
        if j: a[P(j - 1)] -= (j - 1 + s) * uL; b[P(j - 1)] += uL
        a[M(j)] -= n / 2; a[Q(j)] += L
    for j in range(K):                           # m, order j
        a, b = newrow(); s = 1j * kw
        a[M(j + 1)] -= 2 * (j + 1); a[M(j)] += (3 * j + s - 1 + n / 2) * uL; b[M(j)] -= uL
        if j: a[M(j - 1)] -= (j - 1 + s) * uL ** 2; b[M(j - 1)] += uL ** 2
        a[P(j)] += n / 2 * uL; a[Q(j)] -= L * uL
    for j in range(K):                           # psi, order j
        a, b = newrow(); a[Q(j + 1)] -= (j + 1); a[Q(j)] += j * uL; a[P(j)] -= 0.5 * uL; a[M(j)] -= 0.5 * uL
    for f, idx in ((1, M), (2, Q)):              # continuity of m, psi at x_N
        a, b = newrow(); a[f * (N + 1) + N] = 1.0
        for j in range(K + 1): a[idx(j)] -= 1.0
    R = np.array(rows[0::2]); Rb = np.array(rows[1::2])
    A[nc:] = R; B[nc:] = Rb
    return A, B
l = 1
for n in (4.4, 14.3, 21.3):
    for kw in (0.0, 6.28, 69.08):
        for (N, K, uL) in ((40, 30, 0.05), (80, 30, 0.05), (80, 40, 0.2), (160, 40, 0.2)):
            A, B = ops(N, K, uL, n, l, kw)
            sg = 0.3 - 1j * kw; mu = np.linalg.eigvals(np.linalg.solve(A - sg * B, B)); mu = mu[np.abs(mu) > 1e-12]; w = sg + 1 / mu + 1j * kw
            planted = -(l + np.arange(5.0))
            err = [np.min(np.abs(w - p)) for p in planted]
            near = w[(np.abs(w.imag) < 3) & (w.real > -6) & (w.real < 4)]
            spur = [v for v in near if np.min(np.abs(v - planted)) > 1e-3]
            s = np.linalg.svd(A - (-0.5 - 1j * kw) * B, compute_uv=False)
            print(f"n {n:5.1f} kw {kw:6.2f} N {N:3d} K {K} uL {uL}: |err| at -1..-5: {' '.join(f'{e:.0e}' for e in err)}; "
                  f"spurious in box {len(spur)}; smin/smax at -0.5: {s[-1] / s[0]:.1e}", flush=True)
