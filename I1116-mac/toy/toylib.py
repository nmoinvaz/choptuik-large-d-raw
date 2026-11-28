import numpy as np
def cheb(N):
    j = np.arange(N + 1); t = np.cos(np.pi * j / N); x = (1 - t) / 2
    c = np.ones(N + 1); c[0] = c[-1] = 2; c *= (-1.0) ** j
    X = np.tile(x, (N + 1, 1)).T; dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(N + 1)); D -= np.diag(D.sum(1))
    return x, D
def ops(N, n, l, kw):
    L = l * (l + n - 1); x, D = cheb(N); I = np.eye(N + 1); Z = 0 * I; X = np.diag(x)
    A = np.block([[X @ (X - I) @ D + I - n / 2 * I + 1j * kw * X, -n / 2 * I, L * I],
                  [n / 2 * I, X @ (X + I) @ D - I + n / 2 * I + 1j * kw * X, -L * I],
                  [-I / 2, -I / 2, X @ D]]).astype(complex)
    B = -np.block([[X, Z, Z], [Z, X, Z], [Z, Z, Z]]).astype(complex)
    A[2 * (N + 1)] = np.concatenate([D[0], -D[0], 0 * D[0]]); B[2 * (N + 1)] = 0
    return A, B, x, D
