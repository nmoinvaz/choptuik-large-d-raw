"""cmx.py SRC A.npz: along lines of constant xi, where c - x is smallest, against t5's bump places."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
g.inv = 0.0
g.table()
N = 768
tj = 2 * np.pi * np.arange(N) / N  # t/2pi in [0, 1)
M = g.M
bump = {0.2: 0.33, 0.3: 0.31, 0.4: 0.44, 0.5: 0.50, 0.6: 0.56, 0.7: 0.58}
print("xi   bump t/2pi  x there  c-x there  min c-x  at t/2pi  x there   c-x over the line: max")
for xi, b in bump.items():
    d, xs = np.empty(len(tj)), np.empty(len(tj))
    for q in range(0, len(tj), M):  # invert takes M points
        part = np.resize(tj[q:q + M], M)
        th, x = g.invert(part, xi)
        c = g.at(g.fields, 3, th, x, 0, g.weights(th, False))[0]
        n = len(tj[q:q + M])
        d[q:q + n], xs[q:q + n] = (c - x)[:n], x[:n]
    j, k = d.argmin(), int(round(b * N)) % N
    print(f"{xi}  {b:.2f}  {xs[k]:.3f}  {d[k]:.4f}  {d[j]:.4f}  {j / N:.3f}  {xs[j]:.3f}  {d.max():.3f}", flush=True)
    h = N // 2
    print(f"     half-period check: max |(c-x)(t) - (c-x)(t + pi)| {np.abs(d[:h] - d[h:]).max():.1e}")
