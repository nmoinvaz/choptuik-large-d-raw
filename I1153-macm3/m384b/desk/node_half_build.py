"""#1153 node-halving part (c): the M 384 seed with a node added at x0/2. Node 0's values are the seed's own centre series summed at x0/2
(driver.renode: series below the first old node, hi part, lo = 0); the other nodes are the seed's. The new segment [x0/2, x0] gets the
solver's own Taylor plan at the state. No solve. Usage: node_half_build.py SEED.npz OUT.npz [FACTOR]  (FACTOR scales the node's position
for the values only: the mutation control, default 1)"""
import json, os, sys
import numpy as np
sys.path.insert(0, "desk")
import series_pieces as sp
from hpkernel.driver import renode

seed, out = sys.argv[1], sys.argv[2]
fac = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
zh, zl, meta = sp.load_state(seed)
M, nodes = int(meta["M"]), list(meta["nodes"])
xn = nodes[0] / 2
s0 = sp.solver(meta)
new = [xn] + nodes
# driver.renode's centre branch sums the unscaled coefficients, which overflow to inf here (sigma 1.2e-4, kc 100); the scaled ones
# (series(..., True)) are summed at x / sigma as its horizon branch does
h, l = s0.series(np.ascontiguousarray(zh), np.ascontiguousarray(zl), 0, True)
S = (np.asarray(h) + np.asarray(l)).reshape(-1, 4, M)
sig = s0.series_scale(0)
v = np.zeros((4, M))
for k in range(S.shape[0] - 1, -1, -1):
    v = v * (xn * fac / sig) + S[k]
assert np.isfinite(v).all()
zh2 = np.concatenate([zh[:2 * M], v.ravel(), zh[2 * M:]])
zl2 = np.concatenate([zl[:2 * M], np.zeros(4 * M), zl[2 * M:]])
zh2, zl2 = np.asarray(zh2, float), np.asarray(zl2, float)
assert len(zh2) == len(zh) + 4 * M
m2 = dict(meta); m2["nodes"] = new
m2["segs"] = [[xn, nodes[0]]] + [list(g) for g in meta["segs"]]
# the old first segment [x0, 2 x0] has 5 steps in the stored plan; planning all 20 segments at M 384 takes over ten minutes, so the new
# segment takes NSTEPS equal steps in x (default 5, argument 4)
nst = int(sys.argv[4]) if len(sys.argv) > 4 else 5
m2["segs"][0] = [float(x) for x in np.linspace(xn, nodes[0], nst + 1)]
m2["state"] = os.path.basename(out)
m2["node_half"] = dict(source=os.path.basename(seed), x0=nodes[0], x_new=xn, value_factor=fac, steps_new_segment=len(m2["segs"][0]) - 1)
np.savez(out, zh=zh2, zl=zl2, meta=json.dumps(m2))
print(f"{out}: nodes {len(nodes)} -> {len(new)}, new node {xn:.6g}, values from the series at {xn*fac:.6g}, new segment steps {len(m2['segs'][0]) - 1}, len z {len(zh2)}")
