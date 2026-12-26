"""kscan.py SOLVER A.npz K,K,...: float64; on the line xi = 0.5, the move of harmonics 0..10 from K to 2K points of t per angle,
and the least dt/dtheta along the line."""
import sys
import time
import numpy as np
sys.path.insert(0, sys.argv[1] + "/rt")
import rt_shoot_map as R

t0 = time.time()
g = R.Map(sys.argv[2])
g.table()
A = g.A
for K in [int(v) for v in sys.argv[3].split(",")]:
    move = g.settled(K)
    N = 2 * K * g.M
    th, x = g.invert(2 * A.pi * A.arr(np.arange(N)) / N, 0.5)
    _, _, a11, a12, a21, a22 = g.coords(th, x, True)
    slope = R.f64((a11 * a22 - a12 * a21) / a22)
    print(f"K {K}: move {move:.1e}; dt/dtheta along the line {slope.min():.3f} .. {slope.max():.3f}; inversion {g.inv:.1e}; "
          f"{time.time() - t0:.0f} s", flush=True)
