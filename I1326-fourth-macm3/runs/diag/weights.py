# weights.py : Lagrange weights in 1/(D-2) of the extrapolation to D 42.75, and what an offset of the stored points does to it
import mpmath as mp

mp.mp.dps = 40
STORED = {45, 46, 47, 50}
for deg in (3, 4, 5):
    nodes = sorted([mp.mpf(x) for x in ("43.75", "44.5", "45", "46", "47", "50")], key=lambda d: abs(1 / (d - 2) - 1 / mp.mpf("40.75")))[:deg + 1]
    t = [1 / (d - 2) for d in nodes]
    x = 1 / mp.mpf("40.75")
    w = [mp.fprod((x - t[j]) / (t[i] - t[j]) for j in range(len(t)) if j != i) for i in range(len(t))]
    off = mp.fsum(wi for wi, d in zip(w, nodes) if d in STORED)
    print(f"deg {deg}: " + ", ".join(f"{float(d):g}: {float(wi):+.1f}" for d, wi in zip(nodes, w))
          + f"; weight on the stored points {float(off):+.1f}, sum of |w| {float(mp.fsum(map(abs, w))):.0f}")
