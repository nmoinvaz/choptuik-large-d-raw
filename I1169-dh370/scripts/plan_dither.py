"""Collect the first step of one segment's plan at dithered tolerances, with whichever build is on the path.
usage: plan_dither.py <hp dir> <M> <segment> <N> <out.json> <state dir>   (the state is stage A's)
The first step of a segment starts from the node's state, which does not depend on tol, so e1 and e2 are the same
at every tol and one unknown (e1 or e2) is fixed by all the points."""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1])
import highm_check as H
M, seg, N = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
st = np.load(f"{sys.argv[6]}/state_M{M}.npz"); zh, zl = st["zh"], st["zl"]
m = H.load(H.source_for(M))[2]
s = H.make_solver(m["D"], M, nodes=m["nodes"], kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=1)
rng = np.random.default_rng(7)
tols = [1e-30] + [1e-30 * (1 + 1e-3 * float(u)) for u in rng.uniform(-1, 1, N - 1)]
rows = []
for t in tols:
    g = s.plan(zh, zl, t, 0.05)[seg]
    rows.append((t.hex(), float(g[0]).hex(), float(g[1]).hex(), float(g[2]).hex()))
json.dump(dict(M=M, seg=seg, kt=m["kt"], rows=rows), open(sys.argv[5], "w"))
print(f"{len(rows)} plans, x0 {float.fromhex(rows[0][1])}, first points {float.fromhex(rows[0][2])!r}")
