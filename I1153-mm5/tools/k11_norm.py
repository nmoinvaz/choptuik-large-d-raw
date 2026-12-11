"""Lower bounds of ||J||_2 by the exact jvp (the kernel has no transpose product), for the f64 LU's noise floor eps ||J||_2.
    python k11_norm.py STATE OUT.json [--kfreeze K] [--threads N] [--probes P] [--mutate]
Probes: 3 random unit vectors; 5 steps of x <- J x / |J x| from the first; the unit vectors at the first entry of each field block and at
the last (one per block). Every ratio |J x| / |x| is a lower bound of ||J||_2; the maximum is reported. Control: the same probes on the
mutated J (--mutate multiplies J x by 0 in the probe, which must give a zero bound and exit 1)."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load

A = sys.argv
state, out = A[1:3]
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
s.set_segs([list(g) for g in s.plan(zh, zl, 1e-30, 0.05)])
n = len(zh)
mut = "--mutate" in A
def jv(v):
    r = s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2]
    return (np.asarray(r[0]) + np.asarray(r[1])) * (0.0 if mut else 1.0)
rng = np.random.default_rng(3)
probes, vals = [], []
def probe(name, x):
    x = x / np.linalg.norm(x)
    y = jv(x)
    vals.append((name, float(np.linalg.norm(y))))
    log(f"{name}: |J x| {vals[-1][1]:.4e}")
    return y
x = rng.standard_normal(n)
y = None
for i in range(3):
    y = probe(f"random {i}", rng.standard_normal(n))
x = rng.standard_normal(n); x /= np.linalg.norm(x)
for i in range(5):
    y = probe(f"power step {i}", x)
    x = y / np.linalg.norm(y)
nb = 4 * (K + 1)
for b in list(range(0, nb, 4)) + [nb - 1]:
    e = np.zeros(n); e[b * M] = 1.0
    probe(f"e_{b * M} (block {b})", e)
best = max(v for _, v in vals)
res = dict(state=os.path.basename(state), kfreeze=kfz, probes=vals, norm_lower_bound=best, eps_norm_lb=2.2e-16 * best)
json.dump(res, open(out, "w"), indent=1)
log(f"||J||_2 >= {best:.4e}; eps ||J|| >= {2.2e-16 * best:.3e}")
sys.exit(1 if best <= 0 else 0)
