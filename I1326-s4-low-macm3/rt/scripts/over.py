"""over.py SRC A.npz: error of harmonics 0..10 of omega_3^+ from K*M points of t, against 32*M points, per line."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
g.inv = 0.0
g.table()
M, F = g.M, 32
tj = 2 * np.pi * np.arange(F * M) / (F * M)
print("xi    max error of harmonics 0..10 of o3+ for K =       1         2         4         8        16")
for xi in (0.3, 0.4, 0.5, 0.6, 0.7):
    v = np.empty(F * M)
    for i in range(0, F * M, 4 * M):
        a, b = g.invert(tj[i:i + 4 * M], xi)
        v[i:i + 4 * M] = np.asarray(g.omegas(a, b, xi)[3], float)
    ref = np.fft.rfft(v)[:11] / len(v)
    row = []
    for K in (1, 2, 4, 8, 16):
        f = np.fft.rfft(v[:: F // K])[:11] / (K * M)
        row.append(f"{np.abs(np.fft.irfft((f - ref) * K * M, K * M)).max():.1e}")
    print(f"{xi:<5}                                            " + "   ".join(row), flush=True)
