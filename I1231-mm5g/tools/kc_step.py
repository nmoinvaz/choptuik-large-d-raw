#!/usr/bin/env python3
"""The Newton step of a planned state at two centre-series orders, no line search: how far the solution of the kc system sits from
the state, and its Delta component (the linear estimate of the Delta change).
    python kc_step.py STATE.npz OUT.json [--threads=2] [--kcs=100,150]"""
import json, sys, time
import numpy as np
from hpkernel.driver import load, make_solver

A = sys.argv
get = lambda k, d: next((a.split("=", 1)[1] for a in A if a.startswith(k + "=")), d)
thr, kcs = int(get("--threads", 2)), [int(x) for x in get("--kcs", "100,150").split(",")]
log = lambda m: print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)
zh, zl, m = load(A[1])
M = int(m["M"])
out = dict(state=A[1].split("/")[-1], D=m["D"], M=M, rows=[])
for kc in kcs:
    s = make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=kc, ks=m["ks"], segs=m["segs"], threads=thr)
    Fh, Fl = s.residual(zh, zl)
    F = np.asarray(Fh) + np.asarray(Fl)
    t = time.time()
    dh, dl, *_ = s.newton_mixed(zh, zl)
    dz = np.asarray(dh) + np.asarray(dl)
    r = dict(kc=kc, F_2=float(np.linalg.norm(F)), F_max=float(np.abs(F).max()), dz_2=float(np.linalg.norm(dz)), dz_max=float(np.abs(dz).max()),
             dz_Delta=float(dz[-1]), dz_block0=float(np.linalg.norm(dz[:4 * M])), seconds=round(time.time() - t))
    out["rows"].append(r)
    log(f"kc {kc}: |F|_2 {r['F_2']:.3e} max {r['F_max']:.3e}; Newton step |dz| {r['dz_2']:.3e} (max {r['dz_max']:.2e}, block 0 {r['dz_block0']:.2e}), dz[Delta] {r['dz_Delta']:+.3e} ({r['seconds']} s)")
    json.dump(out, open(A[2], "w"), indent=1)
