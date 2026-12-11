"""Accuracy of a weak_dir run's f64 LU step by the exact jvp: r = J dz + F (dz and F from the run's _X.npz), relative to |F|.
    python k11_lu_check.py STATE X.npz OUT.json [--kfreeze K] [--threads N] [--mutate]
The state's stored plan unless --plan asked (as weak_dir.py). A solve that is accurate gives |r| / |F| near 1e-8 or below; one at its noise floor
gives order 1. Controls: J is linear (|J 0.01 dz| = 0.01 |J dz|); --mutate checks 1.01 dz instead, which on an accurate solve raises |r| / |F| from ~0 to ~0.01."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load

A = sys.argv
state, xnpz, out = A[1:4]
arg = lambda k, d: type(d)(A[A.index(k) + 1]) if k in A else d
thr, kfz = arg("--threads", 14), arg("--kfreeze", 0)
def log(m): print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)
zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
if kfz:
    meta["kfreeze"] = kfz
M, K = int(meta["M"]), len(meta["nodes"])
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, log)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s
if "--plan" in A and A[A.index("--plan") + 1] == "asked":   # default: the state's stored plan, as weak_dir.py
    plan = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
    s.set_segs(plan)
else:
    plan = ch.segs
n = len(zh)
d = np.load(xnpz)
dz, F = d["dz"], d["F"]
fin = np.isfinite(F)
nF = float(np.linalg.norm(F[fin]))
jv = lambda v: (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2])
dzs = dz * (1.01 if "--mutate" in A else 1.0)
Jdz = jv(dzs)
r = Jdz + F
J1 = jv(0.01 * dz)
res = dict(state=os.path.basename(state), kfreeze=kfz, steps=sum(len(g) - 1 for g in plan), F_2=nF, dz_2=float(np.linalg.norm(dz)),
           Jdz_2=float(np.linalg.norm(Jdz)), r_2=float(np.linalg.norm(r)), r_over_F=float(np.linalg.norm(r) / nF),
           lin_check=float(np.linalg.norm(J1) / (0.01 * np.linalg.norm(jv(dz)))))
ok = {"linear": abs(res["lin_check"] - 1) < 1e-6}
res["controls"] = ok
json.dump(res, open(out, "w"), indent=1)
log(f"|F| {nF:.4e} |dz| {res['dz_2']:.4e} |J dz| {res['Jdz_2']:.4e} |J dz + F| {res['r_2']:.4e} = {res['r_over_F']:.3e} |F|; linearity {res['lin_check']:.9f}")
sys.exit(0 if all(ok.values()) else 1)
