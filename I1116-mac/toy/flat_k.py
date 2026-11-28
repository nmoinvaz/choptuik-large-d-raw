# flat background, harmonic k: s = lam + i k omega; K row replaces psi's x = 0 row. Eigenvalues should be -(l+j) - i k omega.
import numpy as np, scipy.linalg as sl, sys
from toylib import cheb
def ops(N, n, l, kw):
    L = l * (l + n - 1); x, D = cheb(N); I = np.eye(N + 1); Z = 0 * I; X = np.diag(x)
    A = np.block([[X @ (X - I) @ D + I - n / 2 * I + 1j * kw * X, -n / 2 * I, L * I],
                  [n / 2 * I, X @ (X + I) @ D - I + n / 2 * I + 1j * kw * X, -L * I],
                  [-I / 2, -I / 2, X @ D]]).astype(complex)
    B = -np.block([[X, Z, Z], [Z, X, Z], [Z, Z, Z]]).astype(complex)
    A[2 * (N + 1)] = np.concatenate([D[0], -D[0], 0 * D[0]]); B[2 * (N + 1)] = 0
    return A, B
l = 1
for n in (4.4, 14.3, 21.0 + 0.3):
    for kw in (0.0, 6.28, 6.28 * 11):
        for N in (40, 80, 160):
            A, B = ops(N, n, l, kw)
            w = sl.eig(A, B, right=False); w = w[np.isfinite(w)] + 1j * kw   # shift back: lam + i k w = -(l + j)
            near = w[(np.abs(w.imag) < 3) & (w.real > -6) & (w.real < 4)]
            near = near[np.argsort(-near.real)]
            planted = -(l + np.arange(5.0))
            err = [np.min(np.abs(w - p)) for p in planted]
            spur = [v for v in near if np.min(np.abs(v - planted)) > 1e-3]
            print(f"n {n:5.1f} kw {kw:6.2f} N {N:3d}: |err| at -1..-5: {' '.join(f'{e:.1e}' for e in err)}; "
                  f"spurious in box: {len(spur)} {np.round(spur[:4], 3)}", flush=True)
