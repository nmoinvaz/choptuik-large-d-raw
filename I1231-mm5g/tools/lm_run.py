#!/usr/bin/env python3
"""Levenberg-Marquardt from a planned state (driver.lm_solve's step, Solver.lm_steps, written out so each stage is timed and
every mu's result is logged; no Newton handover).  Needs HP_DENSE_M_MAX >= M (the dense double-double J, G = J^T J and one LU
per mu: about 4 x 3.8 GB at M 256).
    HP_DENSE_M_MAX=256 python lm_run.py STATE.npz OUT_PREFIX [--threads=8] [--it=30] [--minutes=60] [--mus=1e-8,1e-6,...]
Writes OUT_PREFIX.json (history) and OUT_PREFIX_state.npz (the last accepted state, plan kept)."""
import json
import sys
import time
import numpy as np
from hpkernel.driver import load, make_solver, rnorm, dd_add, dd_norm, save

A = sys.argv
state, pre = A[1], A[2]
get = lambda k, d: next((a.split("=", 1)[1] for a in A if a.startswith(k + "=")), d)
thr, itmax, minutes = int(get("--threads", 8)), int(get("--it", 30)), float(get("--minutes", 60))
mus = [float(x) for x in get("--mus", "1e-8,1e-6,1e-4,1e-2,1").split(",")]
log = lambda m: print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)
zh, zl, m = load(state)
M = int(m["M"])
s = make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m["segs"], threads=thr)
t0 = time.time()
hist = []
Dl = lambda zh, zl: float(zh[-1]) + float(zl[-1])
Delta0 = Dl(zh, zl)
log(f"D {m['D']} M {M} L {len(zh)}, mus {mus}, cap {itmax} it or {minutes} min, threads {thr}")
for it in range(itmax):
    if time.time() - t0 > minutes * 60:
        log("time cap")
        break
    t1 = time.time()
    steps, Fh, Fl = s.lm_steps(zh, zl, mus)
    n0 = rnorm(Fh, Fl)
    mx0 = float(np.abs(np.asarray(Fh) + np.asarray(Fl)).max())
    t2 = time.time()
    rec = dict(it=it, F2=n0, Fmax=mx0, t_steps=round(t2 - t1, 1), mus=[])
    best = None
    for mu, (dh, dl) in zip(mus, steps):
        th, tl = dd_add(zh, zl, np.asarray(dh), np.asarray(dl))
        Th, Tl = s.residual(th, tl)
        n1 = rnorm(Th, Tl)
        mx1 = float(np.abs(np.asarray(Th) + np.asarray(Tl)).max())
        dz = dd_norm(np.asarray(dh), np.asarray(dl))
        dD = Dl(th, tl) - Dl(zh, zl)
        rec["mus"].append(dict(mu=mu, F2=n1, Fmax=mx1, dz=dz, dDelta=dD))
        log(f"  it {it} mu {mu:g}: |F|_2 {n1:.4e} ({n1 / n0:.4f}x), max {mx1:.3e}, |dz| {dz:.2e}, dDelta {dD:+.2e}")
        if np.isfinite(n1) and (best is None or n1 < best[0]):
            best = (n1, mu, th, tl, dz)
    t3 = time.time()
    rec["t_total"] = round(t3 - t1, 1)
    hist.append(rec)
    json.dump(dict(state=state.split("/")[-1], Delta0=Delta0, hist=hist), open(pre + ".json", "w"), indent=1)
    if best is None or best[0] >= n0:
        log(f"lm {it}: |F|_2 {n0:.4e} (max {mx0:.3e}): no mu decreases it ({t3 - t1:.0f} s: steps {t2 - t1:.0f}, F evals {t3 - t2:.0f})")
        break
    n1, mu, zh, zl, dz = best
    rec["best_mu"] = mu
    log(f"lm {it}: |F|_2 {n0:.4e} -> {n1:.4e} (mu {mu:g}, |dz| {dz:.1e}) Delta {Dl(zh, zl):.15f} ({t3 - t1:.0f} s: steps {t2 - t1:.0f}, F evals {t3 - t2:.0f})")
    save(pre + "_state.npz", np.asarray(zh), np.asarray(zl), dict(m, lm_it=it + 1))
log(f"end: Delta moved {Dl(zh, zl) - Delta0:+.3e} over {len(hist)} iterations, {time.time() - t0:.0f} s")
