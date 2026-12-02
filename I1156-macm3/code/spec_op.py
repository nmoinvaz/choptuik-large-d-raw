#!/usr/bin/env python3
"""#1156 instrument: the spectrum of ell_collapse.py's linear vacuum operator, and RK4's amplification at its step.

    python3 spec_op.py MATTER_DIR OUT.csv D[,D...] DX[,DX...] [--eps=0.5] [--cfl=0.3] [--planted]

At a = alpha = 1 and l = 0 the right-hand side of ell_collapse.compute_rhs (Evans differencing at the centre, the
outgoing condition at r_max, the Kreiss-Oliger term of strength eps) is linear in the state (chi, X, Pt). Its matrix
is built column by column from compute_rhs itself on the grid of ell_collapse.make_grid(dx, 0.05, 30) (X[0], which
the code holds at 0, is left out). No right-hand side reads chi at l = 0 except chi's own dissipation, so the matrix is
block triangular: its spectrum is that of the (X, Pt) block and of the chi-chi block. The (X, Pt) block's entries span
hundreds of decades at large D (r^N), so its eigenvalues are taken of the similar matrix W^(1/2) A W^(-1/2), with the
weights of the Evans energy (u_i = r_i^N (r_{i+1} - r_{i-1}) for X_i, v_i = (r_{i+1}^(N+1) - r_{i-1}^(N+1))/(N+1) for
Pt_i), in which the matrix is well scaled; --raw takes them of A itself, as the first version did. For each (D, dx): max Re lambda (H2: the semi-discrete operator grows), the step
the code takes there, dt = cfl min(dr) (cfl_dt at a = alpha = 1), max over the spectrum of |R(dt lambda)| with
R(z) = 1 + z + z^2/2 + z^3/6 + z^4/24 (H1: RK4 leaves its stability region), the growth that amplification predicts over
t = 7, max|R|^(7/dt), and the grid index where the eigenvector of the largest |R| peaks.
Checks (exit 1 on failure): at D = 4, max |R| <= 1 + 1e-9 (the code converges there). --planted reverses the
dissipation: with K = A(eps) - A(0), the Kreiss-Oliger matrix, it takes A(0) - K (compute_rhs applies the term only for
eps > 0, so passing -eps would give A(0)); then max Re lambda must exceed 1 at every (D, dx), the instrument's
must-fail control.
"""
import csv
import os
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
import ell_collapse as ec  # noqa: E402


def opt(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


out = sys.argv[2]
Ds = [float(v) for v in sys.argv[3].split(",")]
dxs = [float(v) for v in sys.argv[4].split(",")]
eps = float(opt("eps", "0.5"))
cfl = float(opt("cfl", "0.3"))
planted = "--planted" in sys.argv
raw = "--raw" in sys.argv


def operator(D, dx, eps):
    n = D - 2.0
    r = ec.make_grid(dx, 0.05, 30.0)
    N = r.shape[0]
    l, L, Ne = 0, 0.0, n
    with np.errstate(divide="ignore"):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
    pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0  # as p358_evolve_v4.run
    a, al = np.ones(N), np.ones(N)
    keep = [i for i in range(3 * N) if i != N]  # X[0] held at 0
    A = np.zeros((len(keep), len(keep)))
    dchi, dX, dPt = np.zeros(N), np.zeros(N), np.zeros(N)
    for col, j in enumerate(keep):
        u = np.zeros(3 * N)
        u[j] = 1.0
        ec.compute_rhs(r, u[:N].copy(), u[N:2 * N].copy(), u[2 * N:].copy(), a, al, n, l, L, dchi, dX, dPt, eps, pw)
        A[:, col] = np.concatenate([dchi, dX, dPt])[keep]
    dt = ec.cfl_dt(r, a, al, cfl)
    return r, A, dt, keep, N


def planted_operator(D, dx):
    """A(0) - K with K = A(eps) - A(0): the dissipation reversed"""
    r, A, dt, keep, N = operator(D, dx, eps)
    A0 = operator(D, dx, 0.0)[1]
    return r, 2 * A0 - A, dt, keep, N


def logdiff_pow(hi, lo, p):  # log(hi^p - lo^p), hi > lo >= 0
    return p * np.log(hi) + np.log1p(-np.exp(p * (np.log(np.maximum(lo, 1e-300)) - np.log(hi))))


def spectrum(D, r, A, keep, N):
    """eigenvalues and eigenvectors (in A's coordinates) of the chi block and the scaled (X, Pt) block"""
    if raw:
        return np.linalg.eig(A)
    n = D - 2.0
    nc = N  # chi_0..chi_{N-1} first in keep, then X_1.., then Pt_0..
    lam_c, V_c = np.linalg.eig(A[:nc, :nc])
    blk = A[nc:, nc:]
    lr = np.log(np.where(r > 0, r, 1.0))
    logu = np.append(n * lr[1:N - 1] + np.log(r[2:] - r[:-2]), n * lr[N - 1] + np.log(2 * (r[N - 1] - r[N - 2])))
    logv = np.empty(N)
    logv[0] = (n + 1) * lr[1] - np.log(n + 1)
    logv[1:N - 1] = logdiff_pow(r[2:], r[:-2], n + 1) - np.log(n + 1)
    logv[N - 1] = logdiff_pow(r[N - 1], r[N - 2], n + 1) - np.log(n + 1)
    logw = np.concatenate([logu, logv])
    logw -= logw.max()
    B = blk * np.exp(0.5 * (logw[:, None] - logw[None, :]))
    lam_b, V_b = np.linalg.eig(B)
    V_b = V_b * np.exp(-0.5 * logw)[:, None]  # back to A's coordinates
    lam = np.concatenate([lam_c, lam_b])
    V = np.zeros((A.shape[0], lam.size), complex)
    V[:nc, :nc] = V_c
    V[nc:, nc:] = V_b
    return lam, V


rows, ok = [], True
for D in Ds:
    for dx in dxs:
        r, A, dt, keep, N = planted_operator(D, dx) if planted else operator(D, dx, eps)
        lam, V = spectrum(D, r, A, keep, N)
        z = dt * lam
        R = np.abs(1 + z + z ** 2 / 2 + z ** 3 / 6 + z ** 4 / 24)
        k = int(np.argmax(R))
        kr = int(np.argmax(lam.real))
        peak = int(np.argmax(np.abs(V[:, k])))
        field = "chi" if keep[peak] < N else "X" if keep[peak] < 2 * N else "Pt"
        idx = keep[peak] % N
        steps = 7.0 / dt
        rows.append(dict(D=D, dx=dx, eps=-eps if planted else eps, cfl=cfl, method="raw" if raw else "scaled", points=N, dt=f"{dt:.4e}", max_re_lambda=f"{lam.real.max():.4e}",
                         lambda_at_max_re=f"{lam[kr]:.4e}", max_abs_lambda_dt=f"{np.abs(z).max():.4f}",
                         max_R=f"{R.max():.12f}", lambda_at_max_R=f"{lam[k]:.4e}",
                         growth_t7=f"{np.exp(min(700.0, steps * np.log(R.max()))):.3e}",
                         mode_peak_field=field, mode_peak_index=idx, mode_peak_r=f"{r[idx]:.3e}"))
        print(rows[-1], flush=True)
        if D == 4.0 and not planted:
            ok &= R.max() <= 1 + 1e-9
        if planted:
            ok &= lam.real.max() > 1.0
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("PASS" if ok else "FAIL", "(planted: dissipation reversed)" if planted else "")
sys.exit(0 if ok else 1)
