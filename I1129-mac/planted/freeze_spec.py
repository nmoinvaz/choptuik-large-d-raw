"""#1129 held item, option (b), a diagnostic (no bar): freeze.py's spectrum of a stored K (kmat's format), as F1 and F2
use it: the 24 smallest singular values by ritz, n below --bar, the gap sigma_{n+1}/sigma_n, |V^T e_Delta|^2 and the
frozen Delta gain. Each vector is also named by its two largest p1 harmonics and its Delta component.
Usage (from this folder): freeze_spec.py K.npz [--bar=1e-34] [--k=24]"""
import sys
import os
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeze as fz  # noqa: E402
import held as hd  # noqa: E402
from band1_family import opt  # noqa: E402


def main(a):
    t0 = time.time()
    Kf = dict(np.load(a[0]))
    L = Kf["JA"].shape[1]
    M = (L - 1) // 6
    bar, k = float(opt("bar", "1e-34")), int(opt("k", "24"))
    K, Ki, gain = fz.kmats(Kf, L)
    sv = fz.ritz(Ki, L, k=k)
    for i, (s, v) in enumerate(sv):
        hk = hd.harm_mp(v[:M], M)
        top = sorted(hk, key=lambda kk: -abs(hk[kk]))[:2]
        print(f"v{i + 1}: sigma {float(s):.4e}; Delta {float(v[L - 1]):+.3e}; p1 harmonics "
              + ", ".join(f"k{kk} {float(abs(hk[kk])):.2e}" for kk in top), flush=True)
    _, _, _, info = fz.frozen(K, Ki, L, sv, bar)
    print(f"freeze_spec: K {os.path.basename(a[0])}, Delta gain {gain:.4e}; below {bar:g}: n {info['n']}, sigma_n "
          f"{info['sigma_n']}, sigma_n+1 {info['sigma_n1']}, gap {info['gap']}, |V^T e_Delta|^2 {info['vDelta2']}, "
          f"frozen Delta gain {info['gainP']}; {time.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
