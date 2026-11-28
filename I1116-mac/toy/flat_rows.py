# flat background, one harmonic with s = lam (k = 0 toy), fields p, m, psi on Chebyshev-Lobatto points in [0, 1]
import numpy as np, scipy.linalg as sl
def cheb(N):
    j = np.arange(N + 1); t = np.cos(np.pi * j / N); x = (1 - t) / 2          # x_0 = 0 ... x_N = 1
    c = np.ones(N + 1); c[0] = c[-1] = 2; c *= (-1.0) ** j
    X = np.tile(x, (N + 1, 1)).T; dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1)); D -= np.diag(D.sum(1))
    return x, D
def ops(N, n, l, scheme):
    L = l * (l + n - 1); x, D = cheb(N); I = np.eye(N + 1); Z = 0 * I; X = np.diag(x)
    # multiplied forms: x(x-1) p' + s x p = -p + n(p+m)/2 - L psi ; x(x+1) m' + s x m = m - n(p+m)/2 + L psi ; x psi' = (p+m)/2
    A = np.block([[X @ (X - I) @ D + I - n / 2 * I, -n / 2 * I, L * I],
                  [n / 2 * I, X @ (X + I) @ D - I + n / 2 * I, -L * I],
                  [-I / 2, -I / 2, X @ D]])
    B = -np.block([[X, Z, Z], [Z, X, Z], [Z, Z, Z]])                          # A v = lam B v  (s x p moves right)
    rows = list(range(3 * (N + 1)))
    Kr = np.concatenate([D[0], -D[0], 0 * D[0]])                              # (p - m)_x(0) = 0
    Kb = np.zeros(3 * (N + 1))
    if scheme == "all":
        pass
    elif scheme == "K_for_psi0":
        A[2 * (N + 1)] = Kr; B[2 * (N + 1)] = Kb
    elif scheme == "K_for_p1":
        A[N] = Kr; B[N] = Kb
    elif scheme == "K_for_m1":
        A[2 * N + 1] = Kr; B[2 * N + 1] = Kb
    elif scheme == "Kfull_for_psi0":      # K(0) = (d_tau + lam) psi(0) + (p+m)(0)/2 - c0 (p - m)_x(0)/2, c0 = 1, d_tau -> 0
        r = np.zeros(3 * (N + 1)); r[0] = 0.5; r[N + 1] = 0.5; r += -0.5 * Kr
        A[2 * (N + 1)] = r; b = np.zeros(3 * (N + 1)); b[2 * (N + 1)] = -1.0; B[2 * (N + 1)] = b
    elif scheme == "K1_for_psi0":         # K(1) = (d_tau + lam) psi(1) + m(1), d_tau -> 0
        r = np.zeros(3 * (N + 1)); r[2 * N + 1] = 1.0
        A[2 * (N + 1)] = r; b = np.zeros(3 * (N + 1)); b[3 * N + 2] = -1.0; B[2 * (N + 1)] = b
    return A, B

n, l = 4, 1
for scheme in ["all", "K_for_psi0", "Kfull_for_psi0", "K1_for_psi0", "K_for_p1", "K_for_m1"]:
    for N in (24, 40):
        A, B = ops(N, n, l, scheme)
        w = sl.eig(A, B, right=False)
        w = w[np.isfinite(w)]
        w = w[np.abs(w) < 12]
        w = np.sort_complex(w)
        lams = np.linspace(-6.3, 1.7, 9)
        smin = [np.linalg.svd(A - lam * B, compute_uv=False)[-1] / np.linalg.norm(A, 2) for lam in lams]
        print(f"{scheme:15s} N {N}: finite |w|<12: {np.round(w, 6)}  smin/|A| at off-points: {min(smin):.1e}..{max(smin):.1e}")
