"""ident.py SRC A.npz: the ray equation r0 and its x derivative r1 on a theta grid angle and between angles, against x,
and the jumps of w and w_x between neighbouring steps."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R

g = R.Map(sys.argv[2], bits=53)
M = g.M
rng = np.random.default_rng(1)
xs = np.r_[0.005, 0.02, 0.05, np.arange(1, 10) / 10, 0.99]
for where, th1 in (("on", g.th[rng.integers(0, M, 24)]), ("between", rng.uniform(0, np.pi, 24))):
    for x1 in xs:
        x = np.full(24, x1)
        L = g.weights(th1, False)
        c, cx = g.at(g.fields, 3, th1, x, 0, L)[0], g.at(g.fields, 3, th1, x, 1, L)[0]
        line = f"{where:7s} x {x1:<5.3f}"
        for els, s, name in ((g.wm, -1, "w-"), (g.wp, 1, "w+")):
            w, wt = g.at(els, 0, th1, x, 0, L)
            wx, wxt = g.at(els, 0, th1, x, 1, L)
            wxx = g.at(els, 0, th1, x, 2, L)[0]
            r0 = np.abs((x + s * c) * wx - g.lam * w + g.om * wt).max() / np.abs(g.lam * w).max()
            r1 = np.abs((g.om * wxt + (x + s * c) * wxx) / wx - (g.lam - 1 - s * cx)).max()
            line += f"   {name} r0 {r0:.1e} r1 {r1:.1e}"
        print(line, flush=True)
for els, name in ((g.wm, "w-"), (g.wp, "w+")):
    worst = [(0, 0), (0, 0)]
    for a, b in zip(els[:-1], els[1:]):
        x = a.hi
        va, vb = g.at_grid(a, x)[0], g.at_grid(b, x)[0]
        da = sum(k * a.f[0, k] * ((x - a.x0) / a.s) ** (k - 1) for k in range(1, a.f.shape[1])) / a.s
        db = sum(k * b.f[0, k] * ((x - b.x0) / b.s) ** (k - 1) for k in range(1, b.f.shape[1])) / b.s
        for i, j in enumerate((np.abs(va - vb).max() / np.abs(vb).max(), np.abs(da - db).max() / np.abs(db).max())):
            if j > worst[i][0]:
                worst[i] = (float(j), float(x))
    print(f"{name} worst jump between steps: value {worst[0][0]:.1e} at x {worst[0][1]:.4f}, x derivative {worst[1][0]:.1e} at x {worst[1][1]:.4f}")
