import sys, json, math
import numpy as np, mpmath as mp
sys.path.insert(0, '/home/sprite/wac24/solver/proof')
import la
mp.mp.dps = 50
rs = []
for p in sys.argv[1:]:
    rs += json.load(open(p))["roots"]
rs.sort(key=lambda r: r["k"])
k = np.array([r["k"] for r in rs], float)
eps = np.array([float(mp.mpf(r["B"]["eps"])) for r in rs])
print("roots", len(k), "k", int(k.min()), "..", int(k.max()))
def fit(n, y, qs):
    X = np.column_stack([np.ones_like(n)] + [n**(-q) for q in qs])
    s = np.abs(X).max(0)
    r = la.lstsq(X/s, y, cov=False)
    return r.x/s, float(np.max(np.abs(r.resid)/np.abs(y))), r.cond
for shift in (0, -1):
    n = k + shift
    print(f"--- n = k{shift:+d}")
    for kmin in (10, 20, 40, 60):
        m = k >= kmin
        for qs in ([1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [0.5, 1], [1, 1.5, 2], [0.8, 1, 2]):
            c, res, cond = fit(n[m], eps[m]*n[m]**1.2, qs)
            print(f"  k>={kmin:3d} q={qs}: C = {c[0]:.6f} a = {['%.4f' % (x/c[0]) for x in c[1:]]} resid {res:.1e} cond {cond:.0e}")
