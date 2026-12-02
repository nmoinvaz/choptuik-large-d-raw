#!/usr/bin/env python3
"""#1153 probe 1: the shape of the sonic valley, c - x over (tau, x), on a converged state above the closing.

    cd choptuik-large-d/hp && python3 p1_valley_profile.py STATE.npz OUT_DIR [--threads 1] [--mutate none|shift]

The state's node b, whose segment holds the valley (the segment with the most plan steps: the plan's steps shrink
like the square root of c - x there, notes/LOW_D.md 17), is integrated along its stored plan with the kernel's Taylor stepper, as
hp/sonic_valley.py's `valley` does (same calls, `s.integrate` one step at a time). At every step the M grid values
of c - x (c is even, period pi in theta on the half grid of M points, theta_j = pi j / M, d/dtau = omega d/dtheta,
omega = 2 pi / Delta) give: the minimum and where, the theta-mean, and the theta-mean of (c - x) itself. The end must
reproduce the next node to 1e-20 (as sonic_valley.py's end_ok).
Fits, near the valley (steps whose minimum lies within 4 gaps): (1) min_theta(c - x) against x, a parabola
g + alpha (x - x_v)^2; (2) c - x against theta at the step nearest x_v, a parabola g + beta (theta - theta_v)^2 over
the 5 grid points around the minimum. The theta-mean of (c - x) at x_v, <c - x>, is what a periodic tilt h(theta) of
the marching variable has to pay for: a march in xi with x = xi + h(theta) b(xi) keeps the p equation's coefficient
x - c - omega h' b negative iff, at b = 1 and fixed x, <c - x> > 0 (h' = (x - c)/omega + eps, eps > 0, integrates to
zero over the period only then).
Outputs: valley_steps.csv (one row per step), valley_fit.json, and valley_profile.npz (c - x on the grid at the steps
within 4 gaps). --mutate shift moves the equations' D by +1e-4 (sonic_valley.py's dshift): the end check must then
fail (exit 1).
"""
import csv
import json
import os
import sys
import time

import numpy as np

from hpkernel.driver import load, make_solver


def opt(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


state, out = sys.argv[1], sys.argv[2]
threads = int(opt("threads", "1"))
mutate = opt("mutate", "none")
os.makedirs(out, exist_ok=True)
zh, zl, m = load(state)
zh, zl = np.asarray(zh), np.asarray(zl)
M, nodes, D = m["M"], list(m["nodes"]), m["D"]
D_eq = D + (1e-4 if mutate == "shift" else 0.0)
s = make_solver(D_eq, M, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=threads)
segs = m["segs"]
z = zh + zl
b = max(range(len(nodes) - 1), key=lambda i: len(segs[i]))  # the valley's segment: the plan's densest
xs = list(segs[b])
o = 2 * M + 4 * M * b
sh, sl = zh[o:o + 4 * M].copy(), zl[o:o + 4 * M].copy()
theta = np.pi * np.arange(M) / M
rows, prof = [], []
t0 = time.time()
for j in range(len(xs)):
    if j:
        r = s.integrate(zh, zl, sh, sl, xs[j - 1:j + 1])
        sh, sl = np.asarray(r[0]), np.asarray(r[1])
    st = (sh + sl).reshape(4, M)
    if not np.all(np.isfinite(st)):
        print(f"NOT finite at step {j}, x {xs[j]}", flush=True)
        sys.exit(1)
    d = st[3] - xs[j]
    i = int(np.argmin(d))
    rows.append(dict(step=j, x=repr(xs[j]), min=float(d[i]), argmin=i, mean=float(d.mean()),
                     frac_below_1e3=float(np.mean(d < 1e-3)), frac_below_1e4=float(np.mean(d < 1e-4))))
    prof.append(d.copy())
wall = time.time() - t0
end_mismatch = float(np.abs((sh - zh[o + 4 * M:o + 8 * M]) + (sl - zl[o + 4 * M:o + 8 * M])).max())
end_ok = end_mismatch <= 1e-20
mins = np.array([r["min"] for r in rows])
x = np.array([float(r["x"]) for r in rows])
g = mins.min()
jv = int(np.argmin(mins))
near = mins < 4 * g
alpha_fit = np.polyfit(x[near] - x[jv], mins[near], 2)
dv = prof[jv]
iv = int(np.argmin(dv))
k = np.arange(iv - 2, iv + 3)
beta_fit = np.polyfit(theta[k % M] + np.pi * (k // M) - theta[iv], dv[k % M], 2)
Delta = float(z[-1]) if "Delta" not in m else float(m["Delta"])
omega = 2 * np.pi / Delta
fit = dict(state=os.path.basename(state), D=D, D_eq=D_eq, M=M, segment=[nodes[b], nodes[b + 1]], steps=len(xs) - 1,
           wall_s=round(wall, 1), threads=threads, end_mismatch=end_mismatch, end_ok=end_ok, Delta=Delta, omega=omega,
           gap=g, x_v=float(x[jv]), theta_index_v=iv, theta_v=float(theta[iv]),
           alpha=float(alpha_fit[0]), alpha_fit_n=int(near.sum()), alpha_fit_const=float(alpha_fit[2]),
           beta=float(beta_fit[0]), beta_fit_const=float(beta_fit[2]),
           mean_c_minus_x_at_xv=float(dv.mean()), max_c_minus_x_at_xv=float(dv.max()),
           mean_c_minus_x_min_over_segment=float(min(r["mean"] for r in rows)),
           frac_theta_below_1e3_at_xv=float(np.mean(dv < 1e-3)), frac_theta_below_1e4_at_xv=float(np.mean(dv < 1e-4)),
           mutate=mutate)
with open(os.path.join(out, "valley_steps.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
json.dump(fit, open(os.path.join(out, "valley_fit.json"), "w"), indent=1)
np.savez_compressed(os.path.join(out, "valley_profile.npz"), x=x[near], cmx=np.array(prof)[near], theta=theta)
print(json.dumps(fit, indent=1), flush=True)
sys.exit(0 if end_ok else 1)
