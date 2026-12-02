#!/usr/bin/env python3
"""#358 probe: one bisection at D = n + 2 with ell_collapse.py at l = 0, its echo reading, and per evolution the
largest |d chi(0)/dt|, a scale proxy for the critical exponent (feasibility for the plan, not the test).

    python3 p358_evolve.py REPO_MATTER_DIR n OUT_PREFIX [--dx=4e-4] [--width=1.0] [--r0=3.0] [--tol=1e-13]
                           [--cap=SECONDS] [--max_runs=K] [--scan_only] [--floor=1e-3] [--cfl=0.3] [--single=A1,A2,...]

raw I1152-mm5's code/s1_evolve.py (the #1152 probe with --dx, --width and --cap) with two additions: --r0, the
Gaussian's centre, and in every line of _bisect.jsonl the largest |d chi(0)/dt| over the run's central samples
(dchi_max, at t_dchi). For a subcritical run near threshold it grows as (A* - A)^(-gamma), with a wiggle of period
Delta / (2 gamma) in ln(A* - A) for a DSS solution. Everything else, the reading included, is s1_evolve.py's.
--floor: the step floor relative to cfl dx (ell_collapse.run()'s dt_floor_rel, 1e-3); a run ends with status 2 when the
step falls below it. --cfl: the Courant factor (0.3, as ell_collapse.run()). --single: evolve only the listed amplitudes, one line each in _bisect.jsonl, then stop.
Stop rule: --cap, wall seconds; before each evolution the run stops if the elapsed time plus the last evolution's
exceeds it, and the bracket reached so far is read and marked capped (exit 5). Exit 3: no bracket in 1e-12 < A < 200;
exit 4: NaN in an evolution.
"""
import hashlib
import json
import os
import platform
import sys
import time

import numpy as np

sys.path.insert(0, sys.argv[1])
CDT = 1e-5


def opt(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


def estimate(t, chi, tmin=0.0):
    """Extrema of chi by sign changes of its differences; Delta from each triple of consecutive extrema."""
    d = np.diff(chi)
    idx = np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1
    tk = t[idx]
    tk = tk[tk > tmin]
    dts = np.diff(tk)
    est = []
    for k in range(1, len(dts)):
        rho = dts[k] / dts[k - 1]
        if 0 < rho < 1:
            est.append(-2 * np.log(rho))
    return tk, np.array(est)


def reading(est):
    return float(np.mean(est[1:3])) if len(est) >= 3 else float("nan")


import ell_collapse as ec  # noqa: E402
import numba  # noqa: E402

n = float(sys.argv[2])
prefix = sys.argv[3]
DX = float(opt("dx", "4e-4"))
WIDTH = float(opt("width", "1.0"))
R0 = float(opt("r0", "3.0"))
FLOOR = float(opt("floor", "1e-3"))
CFL = float(opt("cfl", "0.3"))
SINGLE = [float(a) for a in opt("single", "").split(",") if a]
tol = float(opt("tol", "1e-13"))
cap = float(opt("cap", "inf"))
max_runs = int(opt("max_runs", "1000000"))
scan_only = "--scan_only" in sys.argv


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


meta = dict(n=n, D=n + 2, dx=DX, width=WIDTH, r0=R0, floor=FLOOR, cfl=CFL, tol=tol, cap=cap, host=platform.node(),
            python=platform.python_version(), numpy=np.__version__, numba=numba.__version__,
            ell_collapse_sha256=sha(ec.__file__), p358_evolve_sha256=sha(__file__))


def run(A, t_end=12.0):
    r = ec.make_grid(DX, 0.05, 30.0)
    chi, X, Pt = ec.initial_data(r, A, R0, WIDTH)
    l, L, Ne = 0, 0.0, n
    with np.errstate(divide="ignore"):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
    pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
    out = ec.evolve(r, chi, X, Pt, n, l, L, t_end, CFL, 0.5, 0.9999, CDT, 7.0, 0.1, 1e9, 0.0, 1, pw, 6.0,
                    FLOOR * DX * CFL, int(t_end / CDT) + 10, 0.0)
    status, t, peak, central = out[0], out[1], out[2], out[3]
    if not np.isfinite(central[:, 2]).all():
        status = -1
    return int(status), float(t), float(peak), central


log = open(prefix + "_bisect.jsonl", "w")
t0 = time.time()
last = 0.0
nrun = 0
capped = False


def step(A):
    global last, nrun
    t1 = time.time()
    s, tt, pk, cen = run(A)
    last = time.time() - t1
    nrun += 1
    tc, xc = cen[:, 0], cen[:, 2]
    ok = np.diff(tc) > 0
    dchi = np.abs(np.diff(xc)[ok] / np.diff(tc)[ok]) if ok.any() else np.zeros(1)
    j = int(np.argmax(dchi))
    log.write(json.dumps(dict(A=A, status=s, t=tt, peak=pk, dchi_max=float(dchi[j]),
                              t_dchi=float(tc[:-1][ok][j]) if ok.any() else 0.0, run_wall=last,
                              wall=time.time() - t0)) + "\n")
    log.flush()
    if s < 0:
        sys.exit(4)
    return s, tt, pk, cen


def stop():
    return nrun >= max_runs or time.time() - t0 + last > cap


if SINGLE:
    for A in SINGLE:
        s, tt, pk, cen = step(A)
        print(f"single A {A!r}: status {s}, t {tt:.4f}, peak {pk:.4f}, {last:.1f} s", flush=True)
    sys.exit(0)
lo = hi = None
best_sub = None
A = 0.05
while 1e-12 < A < 200:  # doubling from 0.05 until a collapse, or halving until a dispersal (A* < 0.05 at large D)
    if stop():
        capped = True
        break
    s, tt, pk, cen = step(A)
    print(f"scan A {A:.4g}: status {s}, t {tt:.3f}, peak {pk:.3f}, {last:.1f} s", flush=True)
    if s == 0:
        lo, best_sub = A, cen
        if hi is not None:
            break
        A *= 2
    else:
        hi = A
        if lo is not None:
            break
        A /= 2
if scan_only or capped:
    json.dump(dict(meta, A_lo=lo, A_hi=hi, n_runs=nrun, capped=capped, scan_only=scan_only,
                   wall=time.time() - t0), open(prefix + "_result.json", "w"))
    print(f"scan stopped: bracket [{lo}, {hi}], {nrun} runs, wall {time.time() - t0:.0f} s", flush=True)
    sys.exit(5 if capped and not scan_only else 0)
if lo is None or hi is None:
    print("no bracket", flush=True)
    sys.exit(3)
while (hi - lo) / hi > tol:
    if stop():
        capped = True
        break
    A = 0.5 * (lo + hi)
    s, tt, pk, cen = step(A)
    if s == 0:
        lo, best_sub = A, cen
    else:
        hi = A
print(f"bracket [{lo!r}, {hi!r}], rel {(hi - lo) / hi:.2e}, wall {time.time() - t0:.0f} s, capped {capped}",
      flush=True)
t, chi = best_sub[:, 0], best_sub[:, 2]
np.save(prefix + "_central_sub.npy", best_sub[:, [0, 2, 4]])
tk, est = estimate(t, chi)
print("extrema t_k:", " ".join(f"{x:.6f}" for x in tk[:40]))
print("Delta per triple:", " ".join(f"{x:.4f}" for x in est))
res = dict(meta, A_lo=lo, A_hi=hi, rel=(hi - lo) / hi, n_runs=nrun, capped=capped, n_extrema=int(len(tk)),
           delta_triples=[float(x) for x in est], n_valid=int(len(est)), reading=reading(est), wall=time.time() - t0)
json.dump(res, open(prefix + "_result.json", "w"))
print(json.dumps(res), flush=True)
sys.exit(5 if capped else 0)
