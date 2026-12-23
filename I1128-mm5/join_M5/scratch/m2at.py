"""M = 2 point at D from a stored M = 3 solution: the known lower-M start of route b's control"""
import json, sys
sys.path.insert(0, "solver/factored_s")
import numpy as np
from gmpy2 import mpfr
import join2_mp as jm, join2_band as jb
jm.setprec(420)
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
D = float(d["D"])
z = np.array([mpfr(x) for x in d["z"]], dtype=object)
z2 = jm.start_from_state((z, int(d["M"])), 2)
ks = jb.order_ks(D)
Jn = jm.Join(D, 2, xl="0.7", ks=ks, K=300, a=0)
y0 = jm.to_scaled(z2, Jn.n, 2)
rec, _, _ = jb.point(D, 2, "0.7", y0, z2[6], 420, mpfr("1e-70"), lambda s: print(s, flush=True), pert="", lm=int(sys.argv[3]))
json.dump(rec, open(out, "w"), indent=1)
sys.exit(0 if rec["converged"] else 1)
