"""#1129 step 2 diagnostic (no pass/fail): the chord's first step predicted from K alone, to explain the controls.
F's linear part at z0 + 1e-10 e_Delta is J delta with J = J_A0 (C2, C2f) or J_A0 + B (main); K = J_A0 + B, so the
predicted Delta - Delta0 after one step is 1e-10 (K^-1 B)[Delta, Delta] for C2 and 0 for main. C2f and C1 add the
constant -K^-1 R_B1(z0) (and R_B2 for C2f). All at 640 bits, the chord's.
Usage: c2lin.py K.npz Z0.json"""
import sys
import os
import json
import time

import numpy as np
from flint import arb, arb_mat, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402


def main():
    Kf, rec = np.load(sys.argv[1]), json.load(open(sys.argv[2]))
    L = Kf["JA"].shape[1]
    t0 = time.time()
    Ki, gain, res = q.kinv(Kf, L)
    ctx.prec = q.BK
    cols = [int(c) for c in Kf["cols"]]
    Bp = Kf["B"]
    cD = cols.index(L - 1)
    bD = arb_mat(L, 1, [sum((arb(float(Bp[p, i, cD])) for p in range(8)), arb(0)) for i in range(L)])
    v = Ki * bD
    kb = v[L - 1, 0]
    print(f"(K^-1 B)[Delta, Delta] {float(kb.mid()):+.6e}; max|B e_Delta| "
          f"{max(abs(float(bD[i, 0].mid())) for i in range(L)):.3e}", flush=True)
    print(f"C2 predicted Delta - Delta0 after step 1: {1e-10 * float(kb.mid()):+.6e} (observed -4.979191e-01)",
          flush=True)
    for nm in ("RB1", "RB2"):
        r = q.from_strs(rec[nm])
        w = Ki * arb_mat(L, 1, list(r))
        print(f"K^-1 {nm}(z0) [Delta] {float(w[L - 1, 0].mid()):+.6e}; max|{nm}| {q.amax(r):.3e}", flush=True)
    print(f"c2lin: {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
