"""Order (k9): |J x_j| (j = 1..4) of weak_dir's asked-plan vectors on the asked plan and on the bisected asked plan, double-double Solver.jvp, no LU.
    python k9_cross.py STATE.npz X.npz OUT.json [--threads N] [--mutate]
Controls that can fail: the asked plan reproduces the run's sigma_exact to 1e-3; a random unit vector gives >= 100 |J x_1| on both plans; --mutate puts random vectors in place of x_j, so the
reproduction control must fail (exit 1)."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
A = sys.argv
state, xf, out = A[1:4]
thr = int(A[A.index("--threads") + 1]) if "--threads" in A else 14
zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s; n = len(zh)
X = np.load(xf); V = X["X"][:, :4].copy(); sig = X["sigma_exact"][:4]
if "--mutate" in A:
    V = np.random.default_rng(3).standard_normal(V.shape); V /= np.linalg.norm(V, axis=0)
asked = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
def bisect(g):
    o = []
    for a, b in zip(g, g[1:]):
        o += [a, (a + b) / 2]
    return o + [g[-1]]
jv = lambda v: float(np.linalg.norm(np.asarray((lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2]))))
r = np.random.default_rng(5).standard_normal(n); r /= np.linalg.norm(r)
res = {}
for name, segs in (("asked", asked), ("bisect", [bisect(g) for g in asked])):
    t = time.time(); s.set_segs(segs)
    res[name] = dict(steps=sum(len(g) - 1 for g in segs), Jx=[jv(V[:, j]) for j in range(4)], random=jv(r))
    print(time.strftime("%H:%M:%S", time.gmtime()), name, res[name], f"{time.time() - t:.0f} s", flush=True)
    json.dump(res, open(out, "w"), indent=1)
ok1 = bool(np.allclose(res["asked"]["Jx"], sig, rtol=1e-3))
ok2 = all(d["random"] >= 100 * d["Jx"][0] for d in res.values())
res["rel_bisect_minus_asked"] = [b / a - 1 for a, b in zip(res["asked"]["Jx"], res["bisect"]["Jx"])]
res["controls"] = dict(asked_reproduces_run=ok1, random_large=bool(ok2))
print(res["rel_bisect_minus_asked"], res["controls"], flush=True)
json.dump(res, open(out, "w"), indent=1)
sys.exit(0 if (ok1 and ok2) else 1)
