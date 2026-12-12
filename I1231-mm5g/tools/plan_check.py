#!/usr/bin/env python3
"""Does the step plan decide the residual floor?  No Newton iteration.
    python plan_check.py STATE.npz OUT.json [--threads=8]
STATE.npz holds its plan a (meta segs).  1. F under plan a and under a fresh plan b = Solver.plan(z, 1e-30, 0.05) (the lift's own
call): |F_a|, |F_b|, |F_a - F_b| (2-norm and max).  2. The f64 Newton step dz at z under plan a (newton_mixed), the exact-jvp
residual |J dz + F| / |F| per block, and the merit |F(z + lam dz)| at lam = 2^0 .. 2^-12, once with plan a held fixed and once
with a fresh plan made at each z + lam dz, each with its departure from the linear model (1 - lam)F when the plan is fixed."""
import json
import sys
import time
import numpy as np
from hpkernel.driver import load, make_solver, dd_add

A = sys.argv
state, out = A[1], A[2]
thr = int(next((a.split("=", 1)[1] for a in A if a.startswith("--threads=")), 8))


def log(m):
    print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)


zh, zl, m = load(state)
M = int(m["M"])
segs_a = m["segs"]
s = make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=segs_a, threads=thr)
n = len(zh)
cnt = lambda g: sum(len(x) - 1 for x in g)
Fv = lambda a, b: (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.residual(a, b))
nrm = np.linalg.norm
log(f"{state.split('/')[-1]}: D {m['D']} M {M} L {n} plan a {cnt(segs_a)} steps, threads {thr}")
Fa = Fv(zh, zl)
segs_b = s.plan(zh, zl, 1e-30, 0.05)
s.set_segs(segs_b)
Fb = Fv(zh, zl)
s.set_segs(segs_a)
same = [list(map(float, g)) for g in segs_b] == [list(map(float, g)) for g in segs_a]
res = dict(state=state.split("/")[-1], D=m["D"], M=M, steps_a=cnt(segs_a), steps_b=cnt(segs_b), plans_equal=same,
           F_a=float(nrm(Fa)), F_b=float(nrm(Fb)), F_ab=float(nrm(Fa - Fb)), Fmax_a=float(np.abs(Fa).max()),
           Fmax_b=float(np.abs(Fb).max()), Fmax_ab=float(np.abs(Fa - Fb).max()))
log(f"plan a {cnt(segs_a)} steps, plan b {cnt(segs_b)} steps, equal {same}: |F_a| {res['F_a']:.3e}  |F_b| {res['F_b']:.3e}  "
    f"|F_a - F_b| {res['F_ab']:.3e}  (max: {res['Fmax_a']:.3e} {res['Fmax_b']:.3e} {res['Fmax_ab']:.3e})")
json.dump(res, open(out, "w"), indent=1)
t = time.time()
dh, dl, Fh, Fl, p0, p1 = s.newton_mixed(zh, zl)
dz = np.asarray(dh) + np.asarray(dl)
np.savez(out.replace(".json", "_dz.npz"), dh=dh, dl=dl)
Jdz = (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(dz), np.zeros(n))[:2])
r = Jdz + Fa
nb = (n - 1) // (4 * M)
rows = [dict(block=b, F=float(nrm(Fa[b * 4 * M:(b + 1) * 4 * M])), r=float(nrm(r[b * 4 * M:(b + 1) * 4 * M]))) for b in range(nb)]
res["step"] = dict(seconds=round(time.time() - t), dz_2=float(nrm(dz)), dz_max=float(np.abs(dz).max()), pivots=[p0, p1],
                   r_over_F=float(nrm(r) / nrm(Fa)), blocks=rows)
log(f"f64 step {res['step']['seconds']} s: |dz| {nrm(dz):.3e}, |J dz + F|/|F| {res['step']['r_over_F']:.3e}; largest block r: "
    f"{max(rows, key=lambda q: q['r'])}")
fixed, replan, dev, steps_b = {}, {}, {}, {}
for k in range(13):
    lam = 2.0 ** -k
    th, tl = dd_add(zh, zl, np.asarray(dh) * lam, np.asarray(dl) * lam)
    s.set_segs(segs_a)
    Fk = Fv(th, tl)
    fixed[f"2^-{k}"] = float(nrm(Fk))
    dev[f"2^-{k}"] = float(nrm(Fk - Fa - lam * Jdz))
    sg = s.plan(th, tl, 1e-30, 0.05)
    s.set_segs(sg)
    replan[f"2^-{k}"] = float(nrm(Fv(th, tl)))
    steps_b[f"2^-{k}"] = cnt(sg)
    log(f"lam 2^-{k}: fixed plan a {fixed[f'2^-{k}']:.3e} (departure from linear {dev[f'2^-{k}']:.2e}), re-planned {replan[f'2^-{k}']:.3e} "
        f"({steps_b[f'2^-{k}']} steps)")
s.set_segs(segs_a)
res["merit_fixed"], res["merit_replanned"], res["departure_fixed"], res["replanned_steps"] = fixed, replan, dev, steps_b
json.dump(res, open(out, "w"), indent=1)
