import sys, os, time, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import mpmath as mp
import certify_M as CM
from flint import acb, ctx
dA = sys.argv[1]; name = sys.argv[2]
mp.mp.dps = 60
ps = open("/home/nathan/Source/out-360s5/p_s2b.txt").read().strip().split(",")
ps[0] = str(mp.mpf(ps[0]) + mp.mpf(dA))
M = 5
ctx.prec = CM.PREC
s = CM.CS.SysM(M)
p = CM.exact_p(ps)
path = (CM.R0[M], CM.path_for(M)[1], "0.2", "0.2")
t = time.time()
_, vals, _, _ = CM.CS.placeholder_start(p, M, path[0], path[1], dirs=[])
y, _, steps = CM.CL.numerics_run(s, vals, CM.CS.W0() * p[1], [[acb(0)] * s.n], path, N=CM.NUM_N, tol=CM.NUM_TOL)
scale = max(1.0, max(abs(complex(y[i].mid())) for i in range(s.nd)))
res = {"name": name, "dA": dA, "sec": time.time() - t, "steps": steps if np.isscalar(steps) else str(steps)[:50], "scale": scale}
for nu in range(1, M + 1, 2):
    v = y[s.idx[("D", nu)]] - y[s.idx[("D", -nu)]].conjugate()
    res[f"J{nu}"] = [v.real.str(15, radius=False), v.imag.str(15, radius=False)]
print(json.dumps(res))
