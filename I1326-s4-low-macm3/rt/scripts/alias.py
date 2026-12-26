"""alias.py SRC A.npz x: the w^- equation between the grid angles at one x, from fine-grid interpolants."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
M, N = g.M, 8 * g.M
x1 = float(sys.argv[3])
th = np.pi * np.arange(N) / N
x = np.full(N, x1)
L = g.weights(th, False)
c = g.at(g.fields, 3, th, x, 0, L)[0]
w, wt = g.at(g.wm, 0, th, x, 0, L)
wx = g.at(g.wm, 0, th, x, 1, L)[0]
r = (x - c) * wx - g.lam * w + g.om * wt
r /= np.abs(g.lam * w).max()
sp = np.abs(np.fft.rfft(r)) / N
print(f"M {M} x {x1}: residual max {np.abs(r).max():.1e}, on the grid {np.abs(r[::8]).max():.1e}")
print("its amplitude near harmonic k: " + "  ".join(f"k{k} {sp[max(0, k - 3):k + 1].max():.1e}" for k in (3, 10, 40, 70, 92, 96, 100, 130, 180, 300)))
for name, v in (("c", c), ("w_x", wx), ("w", w)):
    s = np.abs(np.fft.rfft(v)) / N / np.abs(v).max()
    print(f"{name:4s} " + "  ".join(f"k{k} {s[max(0, k - 3):k + 1].max():.1e}" for k in (10, 40, 70, 92, 96)))
