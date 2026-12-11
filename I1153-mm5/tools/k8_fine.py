"""Order (k8): |J x_j| of the asked-plan run's weak vectors on finer plans (double-double Solver.jvp, no LU): an upper bound on sigma of that plan's J for j = 1.
    python k8_fine.py STATE.npz X_ASKED.npz OUT.json [--threads N] [--mutate]
Plans: stored (control, k7_cross: 1.506e-7), asked (control, 1.3766e-7), fine (tol 1e-31, hmax 0.005), tol40 (tol 1e-40), bisect (every asked step split in two).
Controls that can fail: asked |J x_1| reproduces the asked run's sigma_exact to 1e-3, stored |J x_1| the k7_cross value (asked-run vector on the stored plan, 1.5059e-7) to 1e-3, random vector >= 100 |J x_1| on every plan; --mutate puts random vectors in place of x_j,
so the reproduction control must fail (exit 1)."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
A = sys.argv
state, xa, out = A[1:4]
thr = int(A[A.index("--threads") + 1]) if "--threads" in A else 14
zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s; n = len(zh)
Xa = np.load(xa); V = Xa["X"][:, :4].copy(); sig_asked = Xa["sigma_exact"][:4]
if "--mutate" in A:
    V = np.random.default_rng(3).standard_normal(V.shape); V /= np.linalg.norm(V, axis=0)
asked = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
def bisect(g):
    o = []
    for a, b in zip(g, g[1:]):
        o += [a, (a + b) / 2]
    return o + [g[-1]]
plans = [("stored", [list(g) for g in ch.segs], [0]), ("asked", asked, [0]),
         ("fine", [list(g) for g in s.plan(zh, zl, 1e-31, 0.005)], [0, 1, 2, 3]),
         ("tol40", [list(g) for g in s.plan(zh, zl, 1e-40, 0.05)], [0, 1, 2, 3]),
         ("bisect", [bisect(g) for g in asked], [0, 1, 2, 3])]
if "--mutate" in A:
    plans = plans[:2]   # the controls only
jv = lambda v: float(np.linalg.norm(np.asarray((lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2]))))
r = np.random.default_rng(5).standard_normal(n); r /= np.linalg.norm(r)
res = {}
for name, segs, js in plans:
    t = time.time(); s.set_segs(segs)
    d = dict(steps=sum(len(g) - 1 for g in segs), Jx={j + 1: jv(V[:, j]) for j in js}); d["random"] = jv(r)
    res[name] = d
    print(time.strftime("%H:%M:%S", time.gmtime()), name, d, f"{time.time() - t:.0f} s", flush=True)
    json.dump(res, open(out, "w"), indent=1)
ok1 = abs(res["asked"]["Jx"][1] / sig_asked[0] - 1) < 1e-3
ok2 = abs(res["stored"]["Jx"][1] / json.load(open(os.path.join(os.path.dirname(out), "k7_cross_M384.json")))["stored"]["asked_vectors"][0] - 1) < 1e-3
ok3 = all(d["random"] >= 100 * d["Jx"][1] for d in res.values())
res["controls"] = dict(asked_reproduces_k7=bool(ok1), stored_reproduces_k7_cross=bool(ok2), random_large=bool(ok3))
print(res["controls"], flush=True)
json.dump(res, open(out, "w"), indent=1)
sys.exit(0 if (ok1 and ok2 and ok3) else 1)
