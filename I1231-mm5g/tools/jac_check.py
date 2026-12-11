#!/usr/bin/env python3
"""Accuracy of a lift start's Newton step by the exact jvp, no Newton iteration: r = J dz + F per block, for the f64 Jacobian step
(Solver.newton_mixed, as the lift's first try) and the dd4 step (tangents=4, dd_base=True, the retry).
    python jac_check.py LOWSTATE.npz M_NEW OUT.json [--threads=2] [--variants=f64,dd4]
The start is the lower-M state resampled (resample_z) and planned (s.plan(z, 1e-30, 0.05)) as highm_check.lift does.
Blocks of F: 0 centre, b = 1..K-1 Taylor steps, K horizon, then the phase row.  J v is Solver.jvp (double-double, exact products).
Controls: linearity |J 0.01 dz| = 0.01 |J dz| (to 1e-6); the mutation 1.01 dz must raise |r| / |F| to about 0.01 (|dz| x 0.01 x |J dz|)."""
import json
import sys
import time
import numpy as np
from hpkernel.driver import load, make_solver, resample_z, dd_add, dd_norm

A = sys.argv
state, Mn, out = A[1], int(A[2]), A[3]
opt = lambda k, d: type(d)(next((a.split("=", 1)[1] for a in A if a.startswith(k + "=")), d))
thr = opt("--threads", 2)
variants = opt("--variants", "f64,dd4").split(",")
KW = {"f64": {}, "dd4": dict(tangents=4, dd_base=True)}


def log(m):
    print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)


zh, zl, m = load(state)
D, Mo, nodes = m["D"], m["M"], list(m["nodes"])
K = len(nodes)
zh, zl = resample_z(zh + zl, Mo, Mn, K)
s = make_solver(D, Mn, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=thr)
segs = s.plan(zh, zl, 1e-30, 0.05)
s.set_segs(segs)
n = len(zh)
log(f"D {D} M {Mo} -> {Mn}: L {n}, steps {sum(len(g) - 1 for g in segs)}, threads {thr}")
jv = lambda v: (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2])
res = dict(state=state.split("/")[-1], D=D, M=Mn, steps=sum(len(g) - 1 for g in segs))
for name in variants:
    t = time.time()
    dh, dl, Fh, Fl, p0, p1 = s.newton_mixed(zh, zl, **KW[name])
    tstep = time.time() - t
    dz = np.asarray(dh) + np.asarray(dl)
    F = np.asarray(Fh) + np.asarray(Fl)
    nF = np.linalg.norm(F)
    Jdz = jv(dz)
    r = Jdz + F
    lin = np.linalg.norm(jv(0.01 * dz)) / (0.01 * np.linalg.norm(Jdz))
    rm = Jdz * 1.01 + F
    blk = lambda v, b: v[b * 4 * Mn:(b + 1) * 4 * Mn]
    rows = []
    for b in range(K + 1):
        rb, Fb = np.linalg.norm(blk(r, b)), np.linalg.norm(blk(F, b))
        rows.append(dict(block=b, F=Fb, r=rb, r_over_Fb=rb / Fb if Fb else None, r_over_F=rb / nF, dz=float(np.abs(blk(dz, b)).max())))
    rows.append(dict(block="phase", F=abs(F[-1]), r=abs(r[-1]), r_over_F=abs(r[-1]) / nF))
    lams = {}
    for lam in (1, 0.5, 0.25, 0.125, 1 / 16, 1 / 64):
        th, tl = dd_add(zh, zl, np.asarray(dh) * lam, np.asarray(dl) * lam)
        lams[str(lam)] = dd_norm(*s.residual(th, tl))
    res[name] = dict(seconds=round(tstep, 1), F_2=nF, dz_2=float(np.linalg.norm(dz)), dz_max=float(np.abs(dz).max()),
                     Jdz_2=float(np.linalg.norm(Jdz)), r_2=float(np.linalg.norm(r)), r_over_F=float(np.linalg.norm(r) / nF),
                     lin_check=float(lin), mutate_r_over_F=float(np.linalg.norm(rm) / nF), pivots=[p0, p1], blocks=rows,
                     F_at_lam=lams, dDelta=float(dz[-1]))
    log(f"{name}: step {tstep:.0f} s, |F| {nF:.3e}, |dz| {res[name]['dz_2']:.3e} (max {res[name]['dz_max']:.2e}), pivots {p0:.1e}..{p1:.1e}, "
        f"|J dz + F| {res[name]['r_2']:.3e} = {res[name]['r_over_F']:.3e} |F|; linearity {lin:.9f}; mutate 1.01 dz -> {res[name]['mutate_r_over_F']:.3e}")
    for q in rows[:6] + rows[-2:]:
        log(f"   block {q['block']}: |F_b| {q['F']:.3e}  |r_b| {q['r']:.3e}  r_b/|F| {q['r_over_F']:.3e}" + (f"  r_b/F_b {q['r_over_Fb']:.3e}" if q.get('r_over_Fb') is not None else ""))
    log("   |F(z + lam dz)|: " + ", ".join(f"{k}: {v:.3e}" for k, v in lams.items()))
    json.dump(res, open(out, "w"), indent=1)
