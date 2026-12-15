#!/usr/bin/env python3
"""#1153 h22: where the built start's error against the converged state sits in the held blocks (m_h, a_h), low and high harmonics.

    python3 hold_split_b4.py BUILT.npz TRUTH.npz Z1.npz [KC]

For each block of the layout, max|built - truth| split at |k| = KC (default 60, the build's --hold_k) with march_rn.p_hi, beside
the copy's (Z1 - truth). The hold takes the harmonics |k| >= KC of m_h and a_h from Z1.
"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import numpy as np  # noqa: E402
from hpkernel.driver import load  # noqa: E402

import march_rn  # noqa: E402


def main():
    b, t, z1 = sys.argv[1:4]
    kc = int(sys.argv[4]) if len(sys.argv) > 4 else 60
    bh, bl, bm = load(b)
    th, tl, _ = load(t)
    ch, cl, _ = load(z1)
    M, K = int(bm["M"]), len(bm["nodes"])
    db, dc = (bh + bl) - (th + tl), (ch + cl) - (th + tl)
    print(f"{'block':10s} {'|built-W|':>10s} {'low':>10s} {'high':>10s}   {'|copy-W|':>10s} {'low':>10s} {'high':>10s}")
    for name, s0, par in march_rn.layout(M, K):
        if s0 < 2 * M + 4 * M * K and name not in ("m_h", "a_h"):
            continue
        x, y = db[s0:s0 + M], dc[s0:s0 + M]
        hx, hy = march_rn.p_hi(x, par, kc), march_rn.p_hi(y, par, kc)
        print(f"{name:10s} {np.abs(x).max():10.3e} {np.abs(x - hx).max():10.3e} {np.abs(hx).max():10.3e}   "
              f"{np.abs(y).max():10.3e} {np.abs(y - hy).max():10.3e} {np.abs(hy).max():10.3e}")


if __name__ == "__main__":
    main()
