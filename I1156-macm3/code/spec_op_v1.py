#!/usr/bin/env python3
"""#1156 instrument: the spectrum of ell_collapse.py's linear vacuum operator, and RK4's amplification at its step.

    python3 spec_op.py MATTER_DIR OUT.csv D[,D...] DX[,DX...] [--eps=0.5] [--cfl=0.3] [--planted]

At a = alpha = 1 and l = 0 the right-hand side of ell_collapse.compute_rhs (Evans differencing at the centre, the
outgoing condition at r_max, the Kreiss-Oliger term of strength eps) is linear in the state (chi, X, Pt). Its matrix
is built column by column from compute_rhs itself on the grid of ell_collapse.make_grid(dx, 0.05, 30) (X[0], which
the code holds at 0, is left out). For each (D, dx): max Re lambda (H2: the semi-discrete operator grows), the step
the code takes there, dt = cfl min(dr) (cfl_dt at a = alpha = 1), max over the spectrum of |R(dt lambda)| with
R(z) = 1 + z + z^2/2 + z^3/6 + z^4/24 (H1: RK4 leaves its stability region), the growth that amplification predicts over
t = 7, max|R|^(7/dt), and the grid index where the eigenvector of the largest |R| peaks.
Checks (exit 1 on failure): at D = 4, max |R| <= 1 + 1e-9 (the code converges there). --planted reverses the sign of
the dissipation (eps -> -eps); then max Re lambda must exceed 0 at every (D, dx), the instrument's must-fail control.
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
if planted:
    eps = -eps


def operator(D, dx):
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


rows, ok = [], True
for D in Ds:
    for dx in dxs:
        r, A, dt, keep, N = operator(D, dx)
        lam, V = np.linalg.eig(A)
        z = dt * lam
        R = np.abs(1 + z + z ** 2 / 2 + z ** 3 / 6 + z ** 4 / 24)
        k = int(np.argmax(R))
        kr = int(np.argmax(lam.real))
        peak = int(np.argmax(np.abs(V[:, k])))
        field = "chi" if keep[peak] < N else "X" if keep[peak] < 2 * N else "Pt"
        idx = keep[peak] % N
        steps = 7.0 / dt
        rows.append(dict(D=D, dx=dx, eps=eps, cfl=cfl, points=N, dt=f"{dt:.4e}", max_re_lambda=f"{lam.real.max():.4e}",
                         lambda_at_max_re=f"{lam[kr]:.4e}", max_abs_lambda_dt=f"{np.abs(z).max():.4f}",
                         max_R=f"{R.max():.12f}", lambda_at_max_R=f"{lam[k]:.4e}",
                         growth_t7=f"{np.exp(min(700.0, steps * np.log(R.max()))):.3e}",
                         mode_peak_field=field, mode_peak_index=idx, mode_peak_r=f"{r[idx]:.3e}"))
        print(rows[-1], flush=True)
        if D == 4.0 and not planted:
            ok &= R.max() <= 1 + 1e-9
        if planted:
            ok &= lam.real.max() > 0
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("PASS" if ok else "FAIL", "(planted: dissipation reversed)" if planted else "")
sys.exit(0 if ok else 1)
