"""#1129 held item, a diagnostic (no bar): the near-null right singular vectors of a stored Jacobian K (kmat's format),
in hp's unscaled variables. Subspace iteration on G = K^-1 K^-T at 640 bits (midpoints), whose top eigenvectors are
the right singular vectors of K's smallest singular values. Each vector is split into the six 48-blocks (p1, c0, node
p, m, c, m_h), Delta, and the odd harmonics of p1 (hstep.py's transform).
Usage (from this folder): nearnull.py K.npz [--k=4] [--its=12] [--plant=rank1]
  --plant=rank1 adds sigma_t u v^T - K v v^T, with u = K^-T v normalized, a planted unit vector v (p1's harmonic 7
  plus 0.5 e_Delta, normalized) and sigma_t 1e-50. That makes v an exact right singular vector of singular value
  sigma_t, the smallest: the diagnostic must return v with |<v_1, v>| > 1 - 1e-20 and sigma_1 within 1e-3 of 1e-50
  relative, or it exits 1."""
import sys
import os
import time

import numpy as np
from flint import arb, arb_mat, ctx
from mpmath import mp, mpf, matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from band1_family import opt  # noqa: E402
import held as h  # noqa: E402

mp.dps = 120


def mid(a):
    return mpf(a.mid().str(110, radius=False))


def orth(cols):
    """modified Gram-Schmidt in mpmath"""
    out = []
    for c in cols:
        v = list(c)
        for u in out:
            d = mp.fsum(a * b for a, b in zip(u, v))
            v = [a - d * b for a, b in zip(v, u)]
        n = mp.sqrt(mp.fsum(a * a for a in v))
        out.append([a / n for a in v])
    return out


def main(a):
    kp = a[0]
    k = int(opt("k", "4"))
    its = int(opt("its", "12"))
    mut = opt("plant", "")
    Kf = dict(np.load(kp))
    L = Kf["JA"].shape[1]
    M = (L - 1) // 6
    t0 = time.time()
    ctx.prec = q.BK
    vp = None
    if mut == "rank1":
        th = [mp.pi * j / M for j in range(M)]
        v = [mp.sin(7 * x + mp.mpf(1) / 3) for x in th] + [mpf(0)] * (L - 1 - M) + [mpf("0.5")]
        n = mp.sqrt(mp.fsum(x * x for x in v))
        vp = [x / n for x in v]
    Ki, gain, res = q.kinv(Kf, L)
    if vp is not None:
        JA, Bp, cols = Kf["JA"], Kf["B"], [int(c) for c in Kf["cols"]]
        ent = []
        for i in range(L):
            for j in range(L):
                s = arb(0)
                for p in range(JA.shape[0]):
                    if JA[p, i, j]:
                        s += arb(float(JA[p, i, j]))
                ent.append(s)
        for c, j in enumerate(cols):
            for i in range(L):
                for p in range(8):
                    if Bp[p, i, c]:
                        ent[i * L + j] += arb(float(Bp[p, i, c]))
        K = arb_mat(L, L, ent)
        va = arb_mat(L, 1, [arb(mp.nstr(x, 110)) for x in vp])
        Kv = K * va
        st = arb("1e-50")
        # K' = K - (K v) v^T + sigma_t u v^T with u = K^-T v / |K^-T v|: K'^T u = sigma_t v and K' maps v-perp as K
        # does, into u-perp, so v is an exact right singular vector of K' with singular value sigma_t
        u = Ki.transpose() * va
        nu = sum((u[i, 0] * u[i, 0] for i in range(L)), arb(0)).sqrt()
        Kp = arb_mat(L, L, [K[i, j] - Kv[i, 0] * va[j, 0] + st * u[i, 0] / nu * va[j, 0]
                            for i in range(L) for j in range(L)])
        eye = arb_mat(L, L, [1 if i == j else 0 for i in range(L) for j in range(L)])
        Ki = Kp.solve(eye, algorithm="approx")
        gain = sum(abs(float(Ki[L - 1, i].mid())) for i in range(L))
        print(f"plant rank1: planted sigma 1e-50 along p1's harmonic 7 + 0.5 e_Delta; gain {gain:.4e}", flush=True)
    KiT = Ki.transpose()
    rng = np.random.default_rng(1)
    X = orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(k)])
    for _ in range(its):
        Xa = arb_mat(L, k, [arb(mp.nstr(X[c][i], 110)) for i in range(L) for c in range(k)])
        Y = Ki * (KiT * Xa)
        X = orth([[mid(Y[i, c]) for i in range(L)] for c in range(k)])
    Xa = arb_mat(L, k, [arb(mp.nstr(X[c][i], 110)) for i in range(L) for c in range(k)])
    Y = KiT * Xa
    names = ["p1", "c0", "p", "m", "c", "m_h"]
    sig = []
    for c in range(k):
        v = X[c]
        lam = mp.sqrt(mp.fsum(mid(Y[i, c]) ** 2 for i in range(L)))
        s = 1 / lam
        sig.append(s)
        blocks = [float(max(abs(x) for x in v[b * M:(b + 1) * M])) for b in range(6)]
        hk = h.harm_mp(v[:M], M)
        top = sorted(hk, key=lambda kk: -abs(hk[kk]))[:4]
        print(f"v{c + 1}: sigma {float(s):.4e}; Delta {float(v[L - 1]):+.3e}; blocks "
              + ", ".join(f"{n} {x:.2e}" for n, x in zip(names, blocks))
              + "; p1 harmonics " + ", ".join(f"k{kk} {float(abs(hk[kk])):.2e}" for kk in top), flush=True)
    print(f"nearnull: K {os.path.basename(kp)}, Delta gain {gain:.4e}, max|K K^-1 - I| {res:.2e}; {its} iterations; "
          f"{time.time() - t0:.0f} s", flush=True)
    if vp is not None:
        dot = abs(mp.fsum(x * y for x, y in zip(X[0], vp)))
        ok = dot > 1 - mpf("1e-20") and abs(sig[0] / mpf("1e-50") - 1) < mpf("1e-3")
        print(f"plant rank1: |<v1, v_planted>| = 1 - {float(1 - dot):.2e}, sigma_1 {float(sig[0]):.4e}: "
              f"{'recovered' if ok else 'NOT recovered'}", flush=True)
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
