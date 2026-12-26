"""bump.py SRC A.npz [BITS]: along lines of constant xi, the light-ray equations and their x derivatives
om w_xt + (x +- c) w_xx = (lam - 1 -+ c_x) w_x, which omega_3 rests on, and omega_3^+- themselves."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=106, dd=True)
import time
print("map built", flush=True)
g.inv = 0.0
g.table()
M = 96
tj = 2 * g.A.pi * g.A.arr(np.arange(M)) / M
res = {}
for xi in (0.2, 0.4, 0.5, 0.6):
    th, x = g.invert(tj, xi)
    L = g.weights(th, False)
    c = g.at(g.fields, 3, th, x, 0, L)[0]
    cx = g.at(g.fields, 3, th, x, 1, L)[0]
    for els, s, name in ((g.wm, -1, "w-"), (g.wp, 1, "w+")):
        w, wt = g.at(els, 0, th, x, 0, L)
        wx, wxt = g.at(els, 0, th, x, 1, L)
        wxx, _ = g.at(els, 0, th, x, 2, L)
        r0 = np.abs((x + s * c) * wx - g.lam * w + g.om * wt) / np.abs(g.lam * w)
        r1 = np.abs((g.om * wxt + (x + s * c) * wxx) / wx - (g.lam - 1 - s * cx))
        i, j = r0.argmax(), r1.argmax()
        print(f"xi {xi}: {name} equation {r0[i]:.1e} at t/2pi {i / M:.2f} x {float(x[i]):.4f}; its x derivative {r1[j]:.1e} at t/2pi {j / M:.2f} x {float(x[j]):.4f}", flush=True)
    o = g.omegas(th, x, xi)
    x = np.asarray(x, float)
    for k, name in ((3, "o3+"), (4, "o3-")):
        sp = np.abs(np.fft.rfft(np.asarray(o[k], float))) / M
        print(f"xi {xi}: {name} harmonics 6..10 {' '.join(f'{v:.1e}' for v in sp[6:11])}; 20 {sp[20]:.1e} 40 {sp[40]:.1e}; x {x.min():.3f}..{x.max():.3f}")
    res[f"{xi}"] = np.array([np.asarray(v, float) for v in (th, x, *o)])
np.savez("logs/bumpdd_" + sys.argv[2].split("/")[-1].replace(".A.npz", "") + ".npz", **res)
