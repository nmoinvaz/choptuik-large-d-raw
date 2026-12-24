"""max |F| at a solved state, and its change with the Taylor step plan: plan made from another state, or at a finer tolerance: SOLVED OTHER R.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import System
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
o8, _ = load_o(sys.argv[2])
quot = json.load(open(sys.argv[3]))["quotients"]
M, K, kf = 32, len(meta["nodes"]), int(meta["kfreeze"])
z, o = [C(np.array(q)) for q in z8[:4]], [C(np.array(q)) for q in o8[:4]]
_, used = with_tail(o, M, 9, 23, None, quot)
def F(zh, tol):
    c = System(meta, meta["D_str"], kf, 2, 500)
    c.plan(zh, tol)
    c.tie_tail({n: v for n, v in used.items() if n > kf})
    return [np.asarray(q) for q in c.F(z)]
block = lambda v: " ".join(f"{np.abs(v[3 * M * b:3 * M * (b + 1)]).max():.1e}" for b in range(K + 1))
base = F(z[0], 1e-38)
print(f"ks 500, plan 1e-38 from the state: |F| by block {block(base[0])}", flush=True)
for label, zh, tol in (("plan 1e-38 from the kf 9 state", o[0], 1e-38), ("plan 1e-44 from the state", z[0], 1e-44), ("plan 1e-50 from the state", z[0], 1e-50)):
    other = F(zh, tol)
    print(f"  change with {label}: {block(sum(y - x for x, y in zip(base, other)))}", flush=True)
