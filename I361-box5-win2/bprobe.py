"""bprobe.py a b K DIR J M [--near=0.83] [nk_point's options]: nk_box.py's ellipse bounds B at the middle of the box, from DIR/poly.json and X.npy, without a sample,
and what the join would give on the box for a largest column --near at the nodes, for several N. An estimate to choose N: not a bound. Run from OUT/code."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.getcwd())
import numpy as np

import nk_box
import nk_point

a = [v for v in sys.argv[1:] if not v.startswith("--")]
lo, hi, K, folder, J, M = Fraction(a[0]), Fraction(a[1]), int(a[2]), a[3], int(a[4]), int(a[5])
near = float(nk_point.kw.get("near", 0.83))
s = nk_box.Box(lo, hi, K, folder, J, M)
p = s.point(Fraction(0))
s.read(p)
s.at(p, Fraction(0))
p.st.derivative_fields()


class Mt:
    e0, w0, rf = float(p.st.e), float(p.st.w), float(p.st.rho)


ex = nk_point.Exact(p.st)
B = [s.ellipse(ex, Mt, v) for v in nk_box.ELL]
for v, b in zip(nk_box.ELL, B):
    print(f"ellipse {v:4.0f}: B {b[0]:.2e} for 1 - X'F', {b[1]:.2e} for X'F", flush=True)
for N in (21, 25, 31, 35, 41, 49, 61):
    best = (np.inf,)
    for v, b in zip(nk_box.ELL, B):
        for d in range(1, N):
            eps = 2 * b[0] * v ** -float(d) / (v - 1)
            cos = np.cos(np.pi * d / (2 * N)) - d * N * 2 ** -30
            val = (near + eps) / cos + eps
            best = min(best, (val, v, d, eps))
    print(f"N {N}: a largest column {near} at the nodes gives {best[0]:.4f} on the box (ellipse {best[1]:.0f}, degree {best[2]}, eps {best[3]:.1e})")
