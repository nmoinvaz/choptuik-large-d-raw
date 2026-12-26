"""spec7.py SRC A.npz xi [xi ...]: the t spectra of the seven unknowns on a line, sampled on 1536 points."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
g.inv = 0.0
g.table()
M, N = g.M, 1536
tj = 2 * np.pi * np.arange(N) / N
bands = (5, 10, 20, 40, 60, 90, 130, 200, 300, 500, 760)
for xi in map(float, sys.argv[3:]):
    o = np.empty((7, N))
    for i in range(0, N, M):
        n = len(tj[i:i + M])
        a, b = g.invert(np.resize(tj[i:i + M], M), xi)
        o[:, i:i + n] = np.asarray(g.omegas(a, b, xi), float)[:, :n]
    print(f"xi {xi}, M {M}: largest harmonic in each band up to k")
    print("      size     " + "".join(f"k{k:<8}" for k in bands))
    for name, v in zip(("w1", "o2+", "o2-", "o3+", "o3-", "o4+", "o4-"), o):
        sp = np.abs(np.fft.rfft(v)) / N
        lo, row = 0, []
        for k in bands:
            row.append(f"{sp[lo:k + 1].max():.1e}")
            lo = k + 1
        print(f"{name:5s} {np.abs(v).max():.1e}  " + "  ".join(row), flush=True)
    np.save(f"logs/spec7_{sys.argv[2].split('/')[-1].replace('.A.npz', '')}_{xi}.npy", o)
