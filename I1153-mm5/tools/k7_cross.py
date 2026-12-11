"""Order (k7): |J x| of the weak vectors of the stored-plan run and of the asked-plan run, each under both plans (double-double Solver.jvp, no LU).
    python k7_cross.py STATE.npz X_STORED.npz X_ASKED.npz OUT.json [--threads N] [--w 4] [--mutate]
Controls that can fail: |J_stored x_stored_j| reproduces the stored run's sigma_exact and |J_asked x_asked_j| the asked run's, to 1e-3 relative; a random unit vector gives |J r| >= 100 sigma;
--mutate replaces the stored run's vectors by random ones, so the first control must fail (exit 1)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
A = sys.argv
state, xs, xa, out = A[1:5]
thr = int(A[A.index("--threads") + 1]) if "--threads" in A else 4
zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s; n = len(zh)
stored = [list(g) for g in ch.segs]
asked = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
Xs, Xa = np.load(xs), np.load(xa)
W = int(A[A.index("--w") + 1]) if "--w" in A else 4
Vs, Va = Xs["X"][:, :W].copy(), Xa["X"][:, :W].copy()
if "--mutate" in A:
    Vs = np.random.default_rng(3).standard_normal(Vs.shape); Vs /= np.linalg.norm(Vs, axis=0)
jv = lambda v: np.linalg.norm(np.asarray((lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2])))
res = {}
for name, segs in (("stored", stored), ("asked", asked)):
    s.set_segs(segs)
    res[name] = dict(steps=sum(len(g) - 1 for g in segs), stored_vectors=[jv(Vs[:, j]) for j in range(W)], asked_vectors=[jv(Va[:, j]) for j in range(W)])
    r = np.random.default_rng(5).standard_normal(n); r /= np.linalg.norm(r)
    res[name]["random"] = jv(r)
    print(name, {k: v for k, v in res[name].items()}, flush=True)
ok1 = bool(np.allclose(res["stored"]["stored_vectors"], Xs["sigma_exact"][:W], rtol=1e-3))
ok2 = bool(np.allclose(res["asked"]["asked_vectors"], Xa["sigma_exact"][:W], rtol=1e-3))
ok3 = all(res[k]["random"] >= 100 * max(res[k]["stored_vectors"] + res[k]["asked_vectors"]) for k in res)
res["controls"] = dict(stored_reproduces_stored_run=ok1, asked_reproduces_asked_run=ok2, random_large=bool(ok3))
print(res["controls"])
json.dump(res, open(out, "w"), indent=1)
sys.exit(0 if (ok1 and ok2 and ok3) else 1)
