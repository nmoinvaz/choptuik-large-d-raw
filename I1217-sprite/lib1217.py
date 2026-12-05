"""#1217 reader: stored tilted-chart states, the centre unknowns' harmonics, hp's centre series (dss.py's recursion, complex safe).

State layout (zh + zl): p1 (M), c0 (M), 21 nodes of (p, m, a, c) (4M each), m_h, a_h (M each), Delta. theta_j = pi j / M on the half grid;
p, m are odd and a, c even under theta -> theta + pi, so the full grid (N = 2M) is [f, -f] for p, m and [f, f] for a, c.
Harmonic index k is in units of omega (period Delta): odd k for p, m, odd-extended p1; even k for a, c, c0.
"""
import json

import numpy as np


def load(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    zz = np.asarray(z["zh"], float) + np.asarray(z["zl"], float)
    M = int(meta["M"])
    K = len(meta["nodes"])
    S = dict(path=path, meta=meta, M=M, D=float(meta["D"]), nodes=list(meta["nodes"]), Delta=float(zz[-1]), z=zz,
             p1=zz[:M].copy(), c0=zz[M:2 * M].copy(), K=K)
    S["omega"] = 2 * np.pi / S["Delta"]
    S["n"] = S["D"] - 2.0
    return S


def node(S, b, full=True):
    """node b's fields (p, m, a, c); full grid (N = 2M) or the stored half grid"""
    M = S["M"]
    o = 2 * M + 4 * M * b
    p, m, a, c = S["z"][o:o + 4 * M].reshape(4, M)
    if not full:
        return p, m, a, c
    return np.concatenate([p, -p]), np.concatenate([m, -m]), np.concatenate([a, a]), np.concatenate([c, c])


def odd(h):
    return np.concatenate([h, -h], axis=-1)


def even(h):
    return np.concatenate([h, h], axis=-1)


# ---------------- harmonic reader (P-harm) ----------------
def harmonics(v, parity, mutate=""):
    """a vector of M half-grid samples of a field of the given parity ('odd' or 'even' under theta -> theta + pi): the full-grid
    harmonics. Returns a dict {(k, 'cos'|'sin'): weight} with f = sum_k w_cos cos k theta + w_sin sin k theta.
    mutate 'kj': the half grid read as a full period (k = j); 'parity': the wrong extension."""
    M = len(v)
    if mutate == "kj":
        F = np.fft.rfft(v)
        out = {}
        for k in range(len(F)):
            w = 1.0 if (k == 0 or 2 * k == M) else 2.0
            out[(k, "cos")] = w * F[k].real / M
            out[(k, "sin")] = -w * F[k].imag / M
        return out
    ext = odd(v) if (parity == "odd") != (mutate == "parity") else even(v)
    N = 2 * M
    F = np.fft.rfft(ext)
    out = {}
    for k in range(len(F)):
        w = 1.0 if (k == 0 or 2 * k == N) else 2.0
        out[(k, "cos")] = w * F[k].real / N
        out[(k, "sin")] = -w * F[k].imag / N
    return out


def significant(h, tol=1e-12):
    return {key: val for key, val in h.items() if abs(val) > tol}


def basis_vectors(M, kmax_p, kmax_c):
    """columns of the centre-unknown subspace (2M): p1 odd k <= kmax_p, c0 even k <= kmax_c, cos and sin; returns (V (2M x d), labels)"""
    th = np.pi * np.arange(M) / M
    cols, labels = [], []
    for k in range(1, kmax_p + 1, 2):
        for name, f in (("cos", np.cos), ("sin", np.sin)):
            v = np.zeros(2 * M)
            v[:M] = f(k * th)
            cols.append(v)
            labels.append(("p1", k, name))
    for k in range(0, kmax_c + 1, 2):
        for name, f in (("cos", np.cos), ("sin", np.sin)):
            if k == 0 and name == "sin":
                continue
            v = np.zeros(2 * M)
            v[M:] = f(k * th)
            cols.append(v)
            labels.append(("c0", k, name))
    return np.array(cols).T, labels


# ---------------- centre series (dss.py recursion; complex safe, batched) ----------------
def _Dk(N):
    k = np.fft.fftfreq(N, d=1.0 / N)
    k[N // 2] = 0.0
    return 1j * k


def _cs(A, B, k):
    s = 0.0
    for j in range(k + 1):
        s = s + A[j] * B[k - j]
    return s


def centre_series(p1, c0, omega, n, Kc, mutate_omega=1.0):
    """DSS.centre_series of solver/dss.py with the derivative done by a complex FFT, so that complex-step perturbations carry through.
    p1, c0: full-grid arrays (..., N) (odd and even extensions). Returns lists P, M, A, C of Kc + 1 arrays."""
    N = p1.shape[-1]
    Dk = _Dk(N)
    om = omega * mutate_omega

    kk = np.fft.rfftfreq(N, d=1.0 / N)
    kk[-1] = 0.0

    def D(f):
        # real and imaginary parts apart: the FFT of a real array must stay real, or its roundoff swamps a complex step of 1e-30
        def d1(g):
            return np.fft.irfft(1j * kk * np.fft.rfft(g, axis=-1), n=N, axis=-1)
        if np.iscomplexobj(f):
            return om * (d1(f.real) + 1j * d1(f.imag))
        return om * d1(f)

    Z = np.zeros_like(p1)
    P = [Z.copy() for _ in range(Kc + 1)]
    M = [Z.copy() for _ in range(Kc + 1)]
    A = [Z.copy() for _ in range(Kc + 1)]
    C = [Z.copy() for _ in range(Kc + 1)]
    A[0] = np.ones_like(p1)
    C[0] = c0.copy()
    P[1] = p1.copy()
    M[1] = -p1.copy()
    cs = _cs
    for k in range(2, Kc + 1):
        PM = [P[j] + M[j] for j in range(Kc + 1)]
        Q2 = [cs(P, P, j) + cs(M, M, j) for j in range(k + 1)]
        s = cs(A, Q2, k)
        A2 = [cs(A, A, j) for j in range(k + 1)]
        t3 = cs(A, A2, k)
        A[k] = (0.5 * s - 0.5 * (n - 1) * t3) / (k + n - 1)
        A2 = [cs(A, A, j) for j in range(k + 1)]
        A2m1 = [A2[j] - (1.0 if j == 0 else 0.0) for j in range(k + 1)]
        C[k] = (n - 1) * cs(C, A2m1, k) / k
        Dp = D(P[k - 1])
        Dm = D(M[k - 1])
        X = [Z, -C[0]] + [(1.0 if j == 2 else 0.0) - C[j - 1] for j in range(2, k + 2)]
        Y = [Z, C[0]] + [(1.0 if j == 2 else 0.0) + C[j - 1] for j in range(2, k + 2)]
        xpx = sum(X[j] * (k - j + 1) * P[k - j + 1] for j in range(1, k + 1))
        xmx = sum(Y[j] * (k - j + 1) * M[k - j + 1] for j in range(1, k + 1))
        xcxp = sum(j * C[j] * P[k - j] for j in range(1, k + 1))
        xcxm = sum(j * C[j] * M[k - j] for j in range(1, k + 1))
        cp = cs(C, P, k)
        cm = cs(C, M, k)
        cpm = cs(C, PM, k)
        r3 = Dp + xpx - xcxp + cp - 0.5 * n * cpm
        r4 = Dm + xmx + xcxm - cm + 0.5 * n * cpm
        c = C[0]
        m11 = c * (1 - k) - 0.5 * n * c
        m12 = -0.5 * n * c
        m21 = 0.5 * n * c
        m22 = c * (k - 1) + 0.5 * n * c
        det = m11 * m22 - m12 * m21
        P[k] = (-r3 * m22 + r4 * m12) / det
        M[k] = (-r4 * m11 + r3 * m21) / det
    return P, M, A, C


def series_state(S, Kc, mutate_omega=1.0):
    """the series' sum at x0 on the full grid: (p, m, a, c), and the term lists"""
    M = S["M"]
    x0 = S["nodes"][0]
    P, Mm, A, C = centre_series(odd(S["p1"]), even(S["c0"]), S["omega"], S["n"], Kc, mutate_omega)
    out = [sum(F[k] * x0 ** k for k in range(Kc + 1)).real for F in (P, Mm, A, C)]
    return out, (P, Mm, A, C)


# ---------------- horizon series (dss.py ssh_series; complex safe, columnwise) ----------------
def _dop(N):
    """spectral d/dtheta matrix (N x N) for the full period grid, Nyquist zeroed"""
    kk = np.fft.rfftfreq(N, d=1.0 / N)
    kk[-1] = 0.0
    E = np.eye(N)
    return np.fft.irfft(1j * kk * np.fft.rfft(E, axis=-1), n=N, axis=-1).T


def ssh_series(m0, a0, omega, n, K, Dop=None):
    """dss.py DSS.ssh_series for one (complex) column: m0, a0 full-grid arrays (N,). Returns lists P, M, A, C (K + 1 each)."""
    N = m0.shape[-1]
    if Dop is None:
        Dop = _dop(N)
    cplx = np.iscomplexobj(m0) or np.iscomplexobj(a0)
    dt = complex if cplx else float

    def D(f):
        return omega * (Dop @ f)

    Z = np.zeros(N, dtype=dt)
    P = [Z.copy() for _ in range(K + 2)]
    M = [Z.copy() for _ in range(K + 2)]
    A = [Z.copy() for _ in range(K + 2)]
    C = [Z.copy() for _ in range(K + 2)]
    A[0] = a0.astype(dt)
    C[0] = np.ones(N, dtype=dt)
    M[0] = m0.astype(dt)
    cs = _cs

    def cstep(Kk):
        A2m1 = [cs(A, A, j) - (1.0 if j == 0 else 0.0) for j in range(Kk + 1)]
        C[Kk + 1] = (Kk * C[Kk] - (n - 1) * cs(C, A2m1, Kk)) / (Kk + 1)

    def pstep(Kk):
        w = [1.0 - C[0]] + [-1.0 - C[1]] + [-C[j] for j in range(2, Kk + 2)]
        W = [w[0]] + [w[j] - w[j - 1] for j in range(1, Kk + 2)]
        V = [(j + 1) * C[j + 1] - j * C[j] for j in range(Kk + 1)]
        PM = [P[j] + M[j] for j in range(Kk + 1)]
        tau_term = -D(P[Kk - 1]) if Kk >= 1 else 0.0
        wpu = sum(W[j] * (Kk - j + 1) * P[Kk - j + 1] for j in range(1, Kk + 2) if Kk - j + 1 >= 0)
        r = tau_term - wpu + cs(V, P, Kk) + cs(C, P, Kk) - 0.5 * n * cs(C, PM, Kk)
        kappa = Kk * (1.0 + C[1]) + C[1] + 1.0 - 0.5 * n
        Mtx = omega * Dop + np.diag(kappa)
        P[Kk] = np.linalg.solve(Mtx, -r)

    for Kk in range(K + 1):
        cstep(Kk)
        pstep(Kk)
        if Kk == K:
            break
        Q2 = [cs(P, P, j) + cs(M, M, j) for j in range(Kk + 1)]
        A2 = [cs(A, A, j) for j in range(Kk + 1)]
        A3 = cs(A, A2, Kk)
        aG = cs(A, Q2, Kk) + (n - 1) * (A[Kk] - A3)
        A[Kk + 1] = (Kk * A[Kk] - 0.5 * aG) / (Kk + 1)
        z = [1.0 + C[0], -1.0 + C[1]] + [C[j] for j in range(2, Kk + 2)]
        Zc = [z[0]] + [z[j] - z[j - 1] for j in range(1, Kk + 2)]
        V = [(j + 1) * C[j + 1] - j * C[j] for j in range(Kk + 1)]
        PM = [P[j] + M[j] for j in range(Kk + 1)]
        tau_term = D(M[Kk]) - (D(M[Kk - 1]) if Kk >= 1 else 0.0)
        zmu = sum(Zc[j] * (Kk - j + 1) * M[Kk - j + 1] for j in range(1, Kk + 2) if Kk - j + 1 >= 0)
        rest = tau_term - zmu - cs(V, M, Kk) - cs(C, M, Kk) + 0.5 * n * cs(C, PM, Kk)
        M[Kk + 1] = rest / (Zc[0] * (Kk + 1))
    return P[:K + 1], M[:K + 1], A[:K + 1], C[:K + 1]


def horizon_unknowns(S):
    """m_h, a_h (M each) of a stored state"""
    M, K = S["M"], S["K"]
    o = 2 * M + 4 * M * K
    return S["z"][o:o + M].copy(), S["z"][o + M:o + 2 * M].copy()
