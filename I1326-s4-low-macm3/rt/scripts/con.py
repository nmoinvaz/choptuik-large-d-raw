"""con.py SRC A.npz [--mutate=w]: omega_3^+ of the converter's quotient against the value of the node constraint, on lines of xi.

The constraint C = d_t omega_1 + mu omega_1 + ((1 - xi) a - (1 + xi) b)/(2 xi) is linear in omega_3^+ with the factor
(1 - xi)(omega_1 + d_2)/2. --mutate=w scales the factor's omega_1 by 1.001 and must make the difference rise where c - x is large."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R
from rt_shoot_check import Eqs

g = R.Map(sys.argv[2], bits=53)
g.inv = 0.0
g.table()
M = g.M
N = 768
q = Eqs(float(g.D), float(g.mu), N)
tj = 2 * np.pi * np.arange(N) / N
out = {}
print("xi    min|factor|  sign changes  max|diff k<=30|  at t/2pi  c-x there  max|diff| where c-x>0.1  diff harmonics 0..10 max  20..40 max")
for xi in (0.07, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
    th, x, c, o = np.empty(N), np.empty(N), np.empty(N), np.empty((7, N))
    for i in range(0, N, M):  # invert takes M points
        n = len(tj[i:i + M])
        a_, b_ = g.invert(np.resize(tj[i:i + M], M), xi)
        th[i:i + n], x[i:i + n] = np.asarray(a_, float)[:n], np.asarray(b_, float)[:n]
        c[i:i + n] = np.asarray(g.at(g.fields, 3, a_, b_, 0, g.weights(a_, False))[0], float)[:n]
        o[:, i:i + n] = np.asarray(g.omegas(a_, b_, xi), float)[:, :n]
    y = np.array(o)
    w1, p2, m2, p3 = y[:4]
    a, b, *_ = q.rest(xi, y)
    C = q.dt(w1) + q.mu * w1 + ((1 - xi) * a - (1 + xi) * b) / (2 * xi)
    fac = (1 - xi) * ((1.001 if "--mutate=w" in sys.argv else 1.0) * w1 + p2 - m2) / 2
    diff = -C / fac
    d = np.asarray(c - x, float)
    sp = np.abs(np.fft.rfft(diff)) / N
    raw = np.abs(diff).max()
    rawd = diff.copy()
    diff = np.fft.irfft(np.where(np.arange(N // 2 + 1) <= 30, np.fft.rfft(diff), 0), N)
    j = np.abs(diff).argmax()
    far = np.abs(diff[d > 0.1]).max() if (d > 0.1).any() else np.nan
    print(f"{xi:<5} {np.abs(fac).min():.2e}    {int((np.diff(np.sign(np.r_[fac, fac[0]])) != 0).sum()):3d}           {abs(diff[j]):.1e}    {j / N:.2f}      {d[j]:.4f}     {far:.1e}                  {sp[:11].max():.1e}             {sp[20:41].max():.1e}   raw max {raw:.1e}  k41..96 {sp[41:97].max():.1e}", flush=True)
    out[f"{xi}"] = np.array([np.asarray(th, float), np.asarray(x, float), d, p3, rawd, fac, w1])
np.savez("logs/con_" + sys.argv[2].split("/")[-1].replace(".A.npz", "") + ".npz", **out)
