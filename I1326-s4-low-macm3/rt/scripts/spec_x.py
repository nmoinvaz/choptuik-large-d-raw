"""spec_x.py SRC A.npz: the theta spectrum (per unit of its size) of w^-, w^+ and c against x."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
M = g.M
print(f"M {M}; u at x = 1 and the rays' ends: w^- steps {len(g.wm)}, w^+ steps {len(g.wp)}")
ks = [10, 20, 30, 40, 56, M // 2 - 8]
print("x      field   " + "  ".join(f"k{k:<6d}" for k in ks))
for x in (1.0, 0.99, 0.97, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05, 0.0):
    for name, els, i in (("w-", g.wm, 0), ("w+", g.wp, 0), ("c", g.fields, 3)):
        v = np.asarray(g.at_grid(g.find(els, x), x)[i], float)
        sp = np.abs(np.fft.rfft(v)) / M / np.abs(v).max()
        print(f"{x:<6} {name:3s}  " + "  ".join(f"{sp[k - 3:k + 1].max():.1e}" for k in ks), flush=True)
