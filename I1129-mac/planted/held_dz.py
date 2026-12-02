"""#1129 held item: each iterate's distance from the planted root z0, split into p1's odd harmonics (hstep.py's
transform, as held.py's harm_np) and the other blocks. Light (no hp evaluation).
Usage (from this folder): held_dz.py START.npz ITER.npz [ITER.npz ...]"""
import sys
import os
import numpy as np
from mpmath import mp, mpf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402
import held as h  # noqa: E402

mp.dps = 60


def tomp(z):
    return [sum(mpf(float(p[i])) for p in z) for i in range(len(z[0]))]


def main(a):
    z0, mt, M, L, D, N, ksf = b.start(a[0])
    x0 = tomp(z0)
    for ip in a[1:]:
        x = tomp(b.load_iter(ip))
        d = [x[i] - x0[i] for i in range(L)]
        c = h.harm_mp(d[:M], M)
        top = sorted(c, key=lambda k: -abs(c[k]))[:4]
        rest = max(abs(v) for v in d[M:L - 1])
        print(f"{os.path.basename(ip)}: Delta - Delta0 {float(d[L - 1]):+.3e}; max|p1 - p1(z0)| "
              f"{float(max(abs(v) for v in d[:M])):.3e}, largest harmonics "
              + ", ".join(f"k{k} {float(abs(c[k])):.2e}" for k in top)
              + f"; other blocks {float(rest):.3e}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
