"""#1129 step 2 diagnostic (no pass/fail): the chord step of the main run, formed from hp's full system instead of the
factored bands. For each iterate z: F_p = F(z) - F(z0), with hp's F at ks KSF, a AF (the series S1 compared R_B with,
4.8e-127 apart at z0), and the step -K^-1 F_p with the stored K. Printed as the chord prints it, so that the two can be
compared line by line. F at 1024 bits, K^-1 at 640.
Usage: hpstep.py START.npz K.npz ITER.npz[,ITER2.npz,...]"""
import sys
import os
import time

import numpy as np
from flint import arb_mat, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from octo_corrector import load_o, o8  # noqa: E402


def main():
    t0 = time.time()
    z0, mt, M, L, D, N = q.setup(sys.argv[1])
    Ki, gain, _ = q.kinv(np.load(sys.argv[2]), L)
    sF = q.solver(mt, D, q.KSF, q.AF)
    F0 = q.hp_rows(sF, z0)
    ctx.prec = q.BC
    D0 = q.psum(z0, L - 1)
    print(f"hp F(ks {q.KSF}, a {q.AF}) at z0: max {q.amax(F0):.3e}; {time.time() - t0:.0f} s", flush=True)
    for p in sys.argv[3].split(","):
        t1 = time.time()
        z8, _ = load_o(p)
        z = [np.ascontiguousarray(v) for v in o8(z8)]
        Fp = q.sub(q.hp_rows(sF, z), F0)
        ctx.prec = q.BC
        dD = float((q.psum(z, L - 1) - D0).mid())
        fm = q.amax(Fp)
        ctx.prec = q.BK
        d = Ki * arb_mat(L, 1, [-v for v in Fp])
        print(f"{os.path.basename(p)}: Delta - Delta0 {dD:+.6e}; max|F| {fm:.3e}; gain max|F| {gain * fm:.3e}; next "
              f"step's Delta {float(d[L - 1, 0].mid()):+.6e}; {time.time() - t1:.0f} s", flush=True)
    print(f"hpstep: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
