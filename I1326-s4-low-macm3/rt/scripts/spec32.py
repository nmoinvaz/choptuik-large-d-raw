"""spec32.py SOLVER A.npz: double-double; the seven unknowns on the line xi = 0.5 at 32 points of t per grid angle, once:
the move of harmonics 0..10 from K to 2K for K = 4, 8, 16, the spectrum by bands, and dt/dtheta along the line."""
import sys
import time
import numpy as np
sys.path.insert(0, sys.argv[1] + "/rt")
import rt_shoot_map as R

t0 = time.time()
g = R.Map(sys.argv[2], bits=106, dd=True)
g.inv = 0.0
g.table()
A = g.A
N = 32 * g.M
th, x = g.invert(2 * A.pi * A.arr(np.arange(N)) / N, 0.5)
o = g.omegas(th, x, 0.5)
slope = 2 * np.pi / N / np.abs(np.diff(R.f64(th)))
print(f"{sys.argv[2]}: dt/dtheta along the line {slope.min():.4f} .. {slope.max():.4f}; inversion {g.inv:.1e}; {time.time() - t0:.0f} s")
V = [R.f64(v) * (np.exp(-1j * np.pi * np.arange(N) / N) if i > 4 else 1) for i, v in enumerate(o)]
k = np.arange(-10, 11)
for K in (4, 8, 16):
    move = max(np.abs(np.fft.fft(v[::32 // (2 * K)])[k] / (2 * K * g.M) - np.fft.fft(v[::32 // K])[k] / (K * g.M)).max() for v in V)
    print(f"K {K} to {2 * K}: move {move:.1e}")
names = "w1 o2+ o2- o3+ o3- o4+ o4-".split()
bands = [0, 11, 40, 80, 160, 320, 640, 1280, 2560, N // 2]
print("largest amplitude by harmonic band from", bands[:-1])
for name, v in zip(names, V):
    f, freq = np.abs(np.fft.fft(v)) / N, np.abs(np.fft.fftfreq(N, 1 / N))
    print(f"{name:4s} " + " ".join(f"{f[(freq >= a) & (freq < b)].max():.1e}" for a, b in zip(bands, bands[1:])))
