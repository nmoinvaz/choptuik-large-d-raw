"""#1129 step 2 diagnostic (no pass/fail): is the chord's first step for C2 linear? For h in a ladder,
F_h = F_A0(z0 + h e_Delta) - F_A0(z0) (hp, ks N - 1, a 2) against h J_A0 e_Delta (the stored jacobian_s parts in
K.npz): the non-linear part NL = F_h - h J_A0 e_Delta, its scaling in h, and the Delta component of the chord step
-K^-1 F_h, split as h (K^-1 B)[Delta, Delta] (linear) and -(K^-1 NL)[Delta] (non-linear). F at 1024 bits, K^-1 at 640.
Usage: lincheck.py START.npz K.npz [--hs=1e-10,1e-13,1e-16,1e-19,1e-22,1e-25]"""
import sys
import os
import time

import numpy as np
from flint import arb, arb_mat, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from band1_family import opt  # noqa: E402


def main():
    z0, mt, M, L, D, N = q.setup(sys.argv[1])
    Kf = np.load(sys.argv[2])
    hs = [float(v) for v in opt("hs", "1e-10,1e-13,1e-16,1e-19,1e-22,1e-25").split(",")]
    t0 = time.time()
    Ki, gain, res = q.kinv(Kf, L)
    sA = q.solver(mt, D, N - 1, q.A0M)
    F0 = q.hp_rows(sA, z0)
    ctx.prec = q.BC
    JA = Kf["JA"]
    jD = [sum((arb(float(JA[p, i, L - 1])) for p in range(JA.shape[0])), arb(0)) for i in range(L)]
    print(f"max|F_A0(z0)| {q.amax(F0):.3e}; max|J_A0 e_Delta| {q.amax(jD):.3e}; {time.time() - t0:.0f} s", flush=True)
    for h in hs:
        e = np.zeros(L)
        e[L - 1] = h
        zh = q.axpy(z0, [e] + [np.zeros(L)] * 7)
        ctx.prec = q.BC
        hD = q.psum(zh, L - 1) - q.psum(z0, L - 1)
        Fh = q.sub(q.hp_rows(sA, zh), F0)
        ctx.prec = q.BC
        NL = [f - hD * j for f, j in zip(Fh, jD)]
        ctx.prec = q.BK
        sF = (Ki * arb_mat(L, 1, Fh))[L - 1, 0]
        sN = (Ki * arb_mat(L, 1, NL))[L - 1, 0]
        hf = float(hD.mid())
        print(f"h {h:.0e} (exact {hf:.6e}): max|F_h| {q.amax(Fh):.3e}, max|NL| {q.amax(NL):.3e}, max|NL|/h^2 "
              f"{q.amax(NL) / hf ** 2:.3e}; Delta after one chord step {hf - float(sF.mid()):+.6e} (linear part "
              f"{hf:+.3e}, -(K^-1 NL)[Delta] {-float(sN.mid()):+.6e}, /h^2 {-float(sN.mid()) / hf ** 2:+.4e})",
              flush=True)
    print(f"lincheck: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
