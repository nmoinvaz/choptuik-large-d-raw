"""#1129 step 2 diagnostic (no pass/fail): jacobian_s's A_0 columns (ks N - 1, a 2; stored in K.npz) against central
differences of hp's F_A0 at z0, in the 49 columns K's B occupies (m_h and Delta) and three guard columns. Central
differences at h leave an h^2 term; two h show it. Reported per column: max|FD - J e_j| / max|J e_j|.
Usage: jaccheck.py START.npz K.npz [--hs=1e-22,1e-25]"""
import sys
import os
import time

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    z0, mt, M, L, D, N = q.setup(sys.argv[1])
    Kf = np.load(sys.argv[2])
    hs = [float(v) for v in opt("hs", "1e-22,1e-25").split(",")]
    JA = Kf["JA"]
    sA = q.solver(mt, D, N - 1, q.A0M)
    cols = [1, M, 2 * M + 1] + [int(c) for c in Kf["cols"]]
    t0 = time.time()
    worst = {h: 0.0 for h in hs}
    for j in cols:
        ctx.prec = q.BC
        Jj = [sum((arb(float(JA[p, i, j])) for p in range(JA.shape[0])), arb(0)) for i in range(L)]
        jm = q.amax(Jj)
        line = [f"column {j}: max|J e_j| {jm:.3e}"]
        for h in hs:
            e = np.zeros(L)
            e[j] = h
            zp = q.axpy(z0, [e] + [np.zeros(L)] * 7)
            zm = q.axpy(z0, [-e] + [np.zeros(L)] * 7)
            ctx.prec = q.BC
            hp_ = q.psum(zp, j) - q.psum(z0, j)
            hm_ = q.psum(z0, j) - q.psum(zm, j)
            Fp, Fm = q.hp_rows(sA, zp), q.hp_rows(sA, zm)
            ctx.prec = q.BC
            fd = [(a - b) / (hp_ + hm_) for a, b in zip(Fp, Fm)]
            r = q.amax([a - b for a, b in zip(fd, Jj)]) / jm if jm else float("nan")
            worst[h] = max(worst[h], r) if jm else worst[h]
            line.append(f"h {h:.0e}: rel {r:.2e}")
        print("; ".join(line) + f"; {time.time() - t0:.0f} s", flush=True)
    print("worst over the B columns: " + ", ".join(f"h {h:.0e} {w:.2e}" for h, w in worst.items()), flush=True)
    print(f"jaccheck: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
