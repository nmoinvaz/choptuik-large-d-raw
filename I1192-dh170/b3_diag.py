#!/usr/bin/env python3
"""b3_diag.py OUT.json STATE.npz KF PLANT [LAMS...]: the first Newton step of qd_window's polish at kfreeze KF with PLANT added to Delta,
and the trials newton_qd would make (lam = 1, 1/2, ...): max |F|, the Newton correction at each trial with its own Jacobian, the largest
component of it, its Delta part, the pivots, and an exception if the trial raises. No polish; PLAN4.md fixes what each number decides.
Run from ~/Source/choptuik-1192/hp with the venv's python (it imports hpkernel and qd_window from there)."""
import json
import os
import sys
import time
from fractions import Fraction

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from hpkernel.driver import load_q, make_solver, qd_axpy, qmax  # noqa: E402

out, path, kf, plant = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
second = "--second" in sys.argv   # after the half step of the first step, the trials of the second step (the stalled one)
args = [a for a in sys.argv[5:] if a != "--second"]
lams = [float(x) for x in args] or [1.0, 0.5, 0.25]
z, m = load_q(path)
z = [np.ascontiguousarray(p) for p in z]
v = sum(Fraction(float(p[-1])) for p in z) + Fraction(plant)
for p in z:
    p[-1] = float(v)
    v -= Fraction(float(p[-1]))
D, M = float(m["D"]), int(m["M"])
s = make_solver(D, M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=2, kfreeze=kf)
s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
rec = dict(path=path, kfreeze=kf, plant=plant, trials=[])


def show(tag, st):
    d = st[:4]
    big = np.abs(np.asarray(d[0]) + np.asarray(d[1]))
    i = int(big.argmax())
    r = dict(tag=tag, F=qmax(st[4:6]), dz=float(np.abs(d[0]).max()), argmax=i, L=len(d[0]), dz_argmax=float(d[0][i]),
             dDelta=float(d[0][-1] + d[1][-1]), piv=[float(st[6]), float(st[7])],
             top5=[(int(j), float(d[0][j])) for j in np.argsort(-big)[:5]])
    print(json.dumps(r), flush=True)
    return r


t0 = time.time()
st = s.newton_q(*z)
rec["base"] = show("base", st)
d = st[:4]
n2 = float(np.linalg.norm(np.asarray(st[4]) + np.asarray(st[5])))
if second:
    z = qd_axpy(0.5, *d, *z)
    st = s.newton_q(*z)
    rec["after_half"] = show("after half step", st)
    d = st[:4]
    n2 = float(np.linalg.norm(np.asarray(st[4]) + np.asarray(st[5])))
    rec["base"] = rec["after_half"]
for lam in lams:
    zt = qd_axpy(lam, *d, *z)
    Ft = s.residual_q(*zt)
    t = dict(lam=lam, F_residual=qmax(Ft), n2_ratio=float(np.linalg.norm(np.asarray(Ft[0]) + np.asarray(Ft[1]))) / n2)
    try:
        stt = s.newton_q(*zt)
        t.update(show(f"lam {lam}", stt), finite=bool(np.isfinite(stt[0]).all() and np.isfinite(stt[4]).all()))
        t["dz_lt_base"] = bool(t["dz"] < rec["base"]["dz"])
    except ValueError as e:
        t["exception"] = repr(e)
        print(json.dumps(t), flush=True)
    rec["trials"].append(t)
    json.dump(rec, open(out, "w"), indent=1)
    print(f"  {time.time() - t0:.0f} s", flush=True)
