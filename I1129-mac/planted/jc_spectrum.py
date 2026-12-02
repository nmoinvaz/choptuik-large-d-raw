"""#1129 held item, a diagnostic (no bar): J^(c) at z0 for each kfreeze c, built from a stored J^(31) (kmat's format)
at 640 bits, and its Delta gain and smallest singular values. With kfreeze c, the horizon block's p rows (r0..r0+M-1,
held.rows0) read Pi_low^(c)(p mismatch) + Pi_high^(c) p1, so
    J^(c)[R, :] = Pi_low^(c) J^(31)[R, :] + Pi_high^(c) E_p1,
with E_p1 the selector of p1's columns, Pi_low^(c) the projector onto the odd harmonics k <= c on the grid
theta_j = pi j / M, Pi_low^(c)[i, j] = (2/M) sum_{k odd <= c} cos(k (theta_i - theta_j)), and Pi_high^(c) = I - Pi_low^(c).
The other rows do not depend on c (H0: rows 144-191 are the only rows that differ).
Check (must hold): at c = 31 the construction returns J^(31)[R, :] to 1e-100 relative to max|J^(31)[R, :]|.
Controls (each must make the c = 31 identity fail by more than 1e-6): --ctl=proj builds Pi_low^(31) without harmonic
31; --ctl=rows takes the rows one block early (r0 = 2 M). A projector that also keeps harmonic 33 is not a control:
Pi_low^(c') J^(31)[R, :] + Pi_high^(c') E_p1 = J^(31)[R, :] for every c' >= 31.
Usage (from this folder): jc_spectrum.py K.npz [--cs=13:31] [--k=4] [--its=12] [--ctl=proj|rows]
Exit 0 iff the check passes (or, with --ctl, iff it fails as it must)."""
import sys
import os
import time

import numpy as np
from flint import arb, arb_mat, ctx
from mpmath import mp, mpf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from band1_family import opt  # noqa: E402
import held as h  # noqa: E402

BK = 640
mp.dps = 120


def mid(a):
    return mpf(a.mid().str(110, radius=False))


def kmat(Kf):
    """J at 640 bits from kmat's parts (planted_s2.kinv's assembly)"""
    ctx.prec = BK
    JA, Bp, cols = Kf["JA"], Kf["B"], [int(c) for c in Kf["cols"]]
    L = JA.shape[1]
    ent = []
    for i in range(L):
        for j in range(L):
            v = arb(0)
            for p in range(JA.shape[0]):
                if JA[p, i, j]:
                    v += arb(float(JA[p, i, j]))
            ent.append(v)
    for c, j in enumerate(cols):
        for i in range(L):
            for p in range(Bp.shape[0]):
                if Bp[p, i, c]:
                    ent[i * L + j] += arb(float(Bp[p, i, c]))
    return [[ent[i * L + j] for j in range(L)] for i in range(L)]


def proj(M, c, drop=()):
    ctx.prec = BK
    th = [arb.pi() * j / M for j in range(M)]
    ks = [k for k in range(1, M, 2) if k <= c and k not in drop]
    return [[sum(((th[i] - th[j]) * k).cos() for k in ks) * 2 / M for j in range(M)] for i in range(M)]


def build(J, M, r0, c, drop=()):
    ctx.prec = BK
    L = len(J)
    P = proj(M, c, drop)
    out = [row[:] for row in J]
    for a in range(M):
        for j in range(L):
            s = arb(0)
            for b in range(M):
                s += P[a][b] * J[r0 + b][j]
            if j < M:
                s += (1 if a == j else 0) - P[a][j]
            out[r0 + a][j] = s
    return out


def near(Jc, L, M, k, its):
    ctx.prec = BK
    A = arb_mat(L, L, [Jc[i][j] for i in range(L) for j in range(L)])
    eye = arb_mat(L, L, [1 if i == j else 0 for i in range(L) for j in range(L)])
    Ki = A.solve(eye, algorithm="approx")
    R = A * Ki - eye
    res = max(abs(float(R[i, j].mid())) for i in range(L) for j in range(L))
    gain = sum(abs(float(Ki[L - 1, i].mid())) for i in range(L))
    KiT = Ki.transpose()
    rng = np.random.default_rng(1)

    def orth(cols):
        out = []
        for col in cols:
            v = list(col)
            for u in out:
                d = mp.fsum(x * y for x, y in zip(u, v))
                v = [x - d * y for x, y in zip(v, u)]
            n = mp.sqrt(mp.fsum(x * x for x in v))
            out.append([x / n for x in v])
        return out

    X = orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(k)])
    for _ in range(its):
        Xa = arb_mat(L, k, [arb(mp.nstr(X[cc][i], 110)) for i in range(L) for cc in range(k)])
        Y = Ki * (KiT * Xa)
        X = orth([[mid(Y[i, cc]) for i in range(L)] for cc in range(k)])
    Xa = arb_mat(L, k, [arb(mp.nstr(X[cc][i], 110)) for i in range(L) for cc in range(k)])
    Y = KiT * Xa
    out = []
    for cc in range(k):
        s = 1 / mp.sqrt(mp.fsum(mid(Y[i, cc]) ** 2 for i in range(L)))
        hk = h.harm_mp(X[cc][:M], M)
        top = sorted(hk, key=lambda kk: -abs(hk[kk]))[:3]
        out.append((s, X[cc][L - 1], top, hk))
    return gain, res, out


def main(a):
    kp = a[0]
    lo, hi = (int(x) for x in opt("cs", "13:31").split(":"))
    k = int(opt("k", "4"))
    its = int(opt("its", "12"))
    mut = opt("ctl", "")
    t0 = time.time()
    Kf = dict(np.load(kp))
    L = Kf["JA"].shape[1]
    M = (L - 1) // 6
    r0 = 3 * M  # one node: p1, c0 and the node's p (held.rows0 with one node is 3 M)
    J = kmat(Kf)
    rb = 2 * M if mut == "rows" else r0
    J31 = build(J, M, rb, 31, (31,) if mut == "proj" else ())
    d = max(abs(float((J31[rb + i][j] - J[rb + i][j]).mid())) for i in range(M) for j in range(L))
    big = max(abs(float(J[rb + i][j].mid())) for i in range(M) for j in range(L))
    ok = d / big <= 1e-100
    print(f"jc_spectrum: K {os.path.basename(kp)} ({L}x{L}, rows {r0}-{r0 + M - 1}); c = 31 identity: max|built - J| "
          f"{d:.3e}, relative {d / big:.3e} (bar 1e-100, rows {rb}-{rb + M - 1}): {'PASS' if ok else 'FAIL'}"
          + (f" [control {mut}: must FAIL by more than 1e-6]" if mut else "") + f"; {time.time() - t0:.0f} s",
          flush=True)
    if mut:
        return 0 if d / big > 1e-6 else 1
    if not ok:
        return 1
    for c in range(lo, hi + 1, 2):
        t1 = time.time()
        Jc = J if c == 31 else build(J, M, r0, c)
        gain, res, out = near(Jc, L, M, k, its)
        print(f"c {c}: Delta gain {gain:.4e}; max|J J^-1 - I| {res:.1e}; sigma "
              + ", ".join(f"{float(s):.3e}" for s, _, _, _ in out)
              + "; v1 Delta {:+.2e}, p1 harmonics ".format(float(out[0][1]))
              + ", ".join(f"k{kk} {float(abs(out[0][3][kk])):.2e}" for kk in out[0][2])
              + f"; {time.time() - t1:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
