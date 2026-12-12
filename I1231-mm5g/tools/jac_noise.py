#!/usr/bin/env python3
"""A planned state's residual noise test and Jacobian check, no Newton iteration:
    python jac_noise.py STATE.npz OUT.json [--threads=2] [--skip_step=1]
STATE.npz holds its plan (meta segs).  1. noise: for 3 random unit v (seeded) and h = 1e-12, 1e-10, 1e-8, the 2-norm of
F(z + h v) - F(z) (z + h v formed in double-double) against |J h v| (Solver.jvp), and the discrepancy |F(z + h v) - F(z) - J h v|.
If F is evaluated cleanly the discrepancy falls as h^2; a noise floor in F shows as a discrepancy independent of h.  The
control mutates J h v by 1.1, which must raise the discrepancy to 0.1 |J h v| where F is linear.  2. the f64 Newton step
(newton_mixed) and |J dz + F| / |F| per block, and |F(z + lam dz)| at lam = 2^0 .. 2^-12."""
import json
import sys
import time
import numpy as np
from hpkernel.driver import load, make_solver, dd_add

A = sys.argv
state, out = A[1], A[2]
opt = lambda k, d: type(d)(next((a.split("=", 1)[1] for a in A if a.startswith(k + "=")), d))
dd4 = int(next((a.split("=",1)[1] for a in __import__("sys").argv if a.startswith("--dd4=")), 0))
thr, skip, skipn = opt("--threads", 2), opt("--skip_step", 0), opt("--skip_noise", 0)


def log(m):
    print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)


zh, zl, m = load(state)
M = int(m["M"])
s = make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m["segs"], threads=thr)
n = len(zh)
log(f"{state.split('/')[-1]}: D {m['D']} M {M} L {n} kc {m['kc']} ks {m['ks']} threads {thr}")
Fv = lambda a, b: (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.residual(a, b))
jv = lambda v: (lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2])
F0 = Fv(zh, zl)
nF = float(np.linalg.norm(F0))
log(f"|F| 2-norm {nF:.4e}, max {np.abs(F0).max():.4e}")
res = dict(state=state.split("/")[-1], D=m["D"], M=M, F_2=nF, F_max=float(np.abs(F0).max()), noise=[])
rng = np.random.default_rng(1231)
for k in range(0 if skipn else 3):
    v = rng.standard_normal(n)
    v /= np.linalg.norm(v)
    Jv = jv(v)
    for h in (1e-12, 1e-10, 1e-8):
        th, tl = dd_add(zh, zl, h * v, np.zeros(n))
        dF = Fv(th, tl) - F0
        Jh = h * Jv
        r = dict(v=k, h=h, dF=float(np.linalg.norm(dF)), Jhv=float(np.linalg.norm(Jh)), disc=float(np.linalg.norm(dF - Jh)),
                 disc_mutated=float(np.linalg.norm(dF - 1.1 * Jh)))
        res["noise"].append(r)
        log(f"noise v{k} h {h:.0e}: |F(z+hv)-F(z)| {r['dF']:.3e}  |J h v| {r['Jhv']:.3e}  |diff - J h v| {r['disc']:.3e}  "
            f"(mutated J x1.1: {r['disc_mutated']:.3e})")
    json.dump(res, open(out, "w"), indent=1)
if not skip:
    t = time.time()
    dh, dl, Fh, Fl, p0, p1 = s.newton_mixed(zh, zl, **(dict(tangents=4, dd_base=True) if dd4 else {}))
    dz = np.asarray(dh) + np.asarray(dl)
    F = np.asarray(Fh) + np.asarray(Fl)
    Jdz = jv(dz)
    r = Jdz + F
    blk = lambda v, b: v[b * 4 * M:(b + 1) * 4 * M]
    nb = (n - 1) // (4 * M)
    rows = [dict(block=b, F=float(np.linalg.norm(blk(F, b))), r=float(np.linalg.norm(blk(r, b)))) for b in range(nb)]
    lams, disc = {}, {}
    for k in range(13):
        th, tl = dd_add(zh, zl, np.asarray(dh) * 2.0 ** -k, np.asarray(dl) * 2.0 ** -k)
        Fk = Fv(th, tl)
        lams[f"2^-{k}"] = float(np.linalg.norm(Fk))
        disc[f"2^-{k}"] = float(np.linalg.norm(Fk - F0 - 2.0 ** -k * Jdz))   # departure from the linear model along dz
    res["step"] = dict(seconds=round(time.time() - t), dz_2=float(np.linalg.norm(dz)), dz_max=float(np.abs(dz).max()), pivots=[p0, p1],
                       r_over_F=float(np.linalg.norm(r) / np.linalg.norm(F)), blocks=rows, F_at_lam=lams, disc_at_lam=disc)
    log(f"f64 step {res['step']['seconds']} s: |dz| {res['step']['dz_2']:.3e} (max {res['step']['dz_max']:.2e}), pivots {p0:.1e}..{p1:.1e}, "
        f"|J dz + F|/|F| {res['step']['r_over_F']:.3e}")
    for q in rows[:6]:
        log(f"   block {q['block']}: |F_b| {q['F']:.3e}  |r_b| {q['r']:.3e}  r_b/|F| {q['r'] / nF:.3e}")
    log("   merit: " + ", ".join(f"{k}: {v:.3e}" for k, v in lams.items()))
    log("   |F(z + lam dz) - F - lam J dz|: " + ", ".join(f"{k}: {v:.3e}" for k, v in disc.items()))
    json.dump(res, open(out, "w"), indent=1)
