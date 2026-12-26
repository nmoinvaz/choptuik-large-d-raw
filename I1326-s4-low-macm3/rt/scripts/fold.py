"""fold.py: low harmonics (0..10) of omega_3^+- from N points of t against those from all 1536, and against the constraint."""
import numpy as np
for xi in ("0.3", "0.5"):
    o = np.load(f"logs/spec7_D9_top0.99_g192_{float(xi)}.npy")
    for k, name in ((3, "o3+"), (4, "o3-")):
        v = o[k]
        ref = np.fft.rfft(v)[:11] / len(v)
        row = []
        for N in (192, 384, 768):
            f = np.fft.rfft(v[:: len(v) // N])[:11] / N
            e = np.fft.irfft((f - ref) * N, N)
            row.append(f"N {N}: max error of harmonics 0..10 {np.abs(e).max():.1e} at t/2pi {np.abs(e).argmax() / N:.2f}")
        print(f"xi {xi} {name}: " + "; ".join(row))
