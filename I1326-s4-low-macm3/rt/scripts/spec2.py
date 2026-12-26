"""spec2.py SRC A.npz x: theta spectra on the grid of every quantity omega_3 is built from, at one x."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
M = g.M
x = np.full(M, float(sys.argv[3]))
L = g.weights(g.th, False)
ks = [10, 20, 30, 40, 56, 72, M // 2 - 4]
print(f"M {M} x {sys.argv[3]}: largest harmonic in each band up to k, over the size")
print("            " + "  ".join(f"k{k:<6d}" for k in ks))
for name, els, i in (("w-", g.wm, 0), ("w+", g.wp, 0), ("a", g.fields, 2), ("c", g.fields, 3)):
    for der in (0, 1, 2):
        if der == 2 and i:
            continue
        v = g.at(els, i, g.th, x, der, L)[0]
        sp = np.abs(np.fft.rfft(v)) / M / np.abs(v).max()
        print(f"{name:3s} d{der}      " + "  ".join(f"{sp[k - 3:k + 1].max():.1e}" for k in ks), flush=True)
c = g.at(g.fields, 3, g.th, x, 0, L)[0]
print(f"x - c from {float(x[0]) - c.max():+.3f} to {float(x[0]) - c.min():+.3f}")
