#!/usr/bin/env python3
"""#1156: one near-vacuum evolution of ell_collapse.py (l = 0) with its central history, for the guard of #358.

    python3 vac_run.py MATTER_DIR OUT_PREFIX D DX [--A=1e-10] [--eps=0.5] [--cfl=0.3] [--t_end=7.0] [--width=1.0]
                       [--noise=0] [--seed=1]

The initial data, grid and call are p358_evolve_v4.py's run() (raw I358-macm3/probes): Gaussian at r0 3, width 1,
make_grid(dx, 0.05, 30), central samples every 1e-5, step floor 1e-3 cfl dx, dispersal test from t = 7, with the
dissipation strength --eps (0.5 in p358_evolve_v4) and the Courant factor --cfl as options. --width: the Gaussian's width (1 in #358). --noise=eta: white noise of standard
deviation eta A added once to chi, X (X[0] kept 0) and Pt at every grid point at t = 0 (numpy default_rng(--seed)), a
planted seed of grid-scale content at a known level, to compare with what rounding (about 1e-16 relative per operation)
puts in. Writes OUT_PREFIX.json
(status, t, g = max |d chi(0)/dt| / A and its time, the growth rate of |d chi(0)/dt| fitted on t >= 4.5, the sha256 of
ell_collapse.py) and OUT_PREFIX_central.npy (t, chi(0) every 10th sample). Exit 0 if status 0, 1 otherwise.
"""
import hashlib
import json
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
import ell_collapse as ec  # noqa: E402


def opt(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


prefix, D, dx = sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
A, eps, cfl, t_end = float(opt("A", "1e-10")), float(opt("eps", "0.5")), float(opt("cfl", "0.3")), float(opt("t_end", "7.0"))
width, noise, seed = float(opt("width", "1.0")), float(opt("noise", "0")), int(opt("seed", "1"))
n = D - 2.0
CDT = 1e-5
r = ec.make_grid(dx, 0.05, 30.0)
chi, X, Pt = ec.initial_data(r, A, 3.0, width)
if noise > 0:
    rng = np.random.default_rng(seed)
    chi = chi + noise * A * rng.standard_normal(r.size)
    X = X + noise * A * rng.standard_normal(r.size)
    X[0] = 0.0
    Pt = Pt + noise * A * rng.standard_normal(r.size)
l, L, Ne = 0, 0.0, n
with np.errstate(divide="ignore"):
    pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
out = ec.evolve(r, chi, X, Pt, n, l, L, t_end, cfl, eps, 0.9999, CDT, 7.0, 0.1, 1e9, 0.0, 1, pw, 6.0,
                1e-3 * dx * cfl, int(t_end / CDT) + 10, 0.0)
status, t, peak, central = int(out[0]), float(out[1]), float(out[2]), out[3]
tc, xc = central[:, 0], central[:, 2]
if not np.isfinite(xc).all():
    status = -1
ok = np.diff(tc) > 0
dchi = np.abs(np.diff(xc)[ok] / np.diff(tc)[ok])
tm = tc[:-1][ok]
j = int(np.argmax(dchi))
late = (tm >= 4.5) & (dchi > 0)
rate = float(np.polyfit(tm[late], np.log(dchi[late]), 1)[0]) if late.sum() > 10 else float("nan")
rec = dict(D=D, dx=dx, A=A, eps=eps, cfl=cfl, t_end=t_end, width=width, noise=noise, seed=seed, status=status, t=t, g=float(dchi[j] / A),
           t_g=float(tm[j]), late_rate=rate, late_max_over_A=float(dchi[late].max() / A) if late.any() else 0.0,
           ell_collapse_sha256=hashlib.sha256(open(ec.__file__, "rb").read()).hexdigest()[:16],
           matter=sys.argv[1])
np.save(prefix + "_central.npy", np.stack([tc[::10], xc[::10]], axis=1))
json.dump(rec, open(prefix + ".json", "w"), indent=1)
print(json.dumps(rec), flush=True)
sys.exit(0 if status == 0 else 1)
