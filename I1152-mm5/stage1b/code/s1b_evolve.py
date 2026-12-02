#!/usr/bin/env python3
"""#1152 stage 1b: one bisection at D = n + 2 to the floating-point limit, and its echo reading by rule R.

    python3 s1b_evolve.py REPO_MATTER_DIR n OUT_PREFIX [--dx=2e-4] [--width=0.75] [--tol=0] [--cap=SECONDS]
                          [--max_runs=K] [--scan_only]

Stage 1's s1_evolve.py (raw I1152-mm5/code) with two changes. --tol=0 (the default) bisects until the midpoint is no
longer strictly between the bracket's ends, the floating-point limit. The reading is rule R, fixed on #358's runs
(raw I358-macm3, p358_summary.py) before any stage-1b run: take the valid triples (0 < rho < 1) of the last
subcritical run's central extrema in time order, each with its own T* = t_c + b rho / (1 - rho); stop at the first
whose last extremum t_c lies within 5 dx of its T*; keep the earlier ones with T* - t_c <= 0.01 (central proper time);
the reading is their mean, none kept means no reading. n_valid_before_stop counts the valid triples before the stop.
The rest is stage 1's, quoted below; its reading, mean of triples 2 and 3, is replaced by rule R.

probes/p2_evolve_l0.py of I1152-mac with two arguments added, as 4.2 specifies: --dx, the grid's step in the sinh
coordinate (make_grid(dx, 0.05, 30)), with the step floor 1e-3 * 0.3 * dx that ell_collapse.run() sets; and --width,
the Gaussian shell's width delta (r0 3). Everything else is the probe's: ell_collapse.evolve() unchanged at l = 0 with
the non-finite r = 0 entries of its power table set to 0 (they multiply factors that vanish there); central samples
every 1e-5 of central proper time; status 0 is dispersal, 1 and 2 are collapse (as ell_bisect.py counts them).
Reading (fixed in 4.2 before any run below D*): the mean of valid triples 2 and 3 of the last subcritical run's
central extrema, Delta_k = -2 ln[(t_{k+1} - t_k) / (t_k - t_{k-1})], a triple valid when that ratio lies in (0, 1).
Stop rule: --cap, wall seconds; before each evolution the run stops if the elapsed time plus the last evolution's
exceeds it, and the bracket reached so far is read and marked capped (exit 5). --max_runs and --scan_only are for the
pilot. Exit 3: no bracket below A = 200; exit 4: NaN in an evolution.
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


RULE_LO, RULE_HI = 5.0, 0.01


def rule_r(t, chi, dx):
    """Rule R: (kept Delta estimates, number of valid triples before the stop)."""
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    kept, nvalid = [], 0
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if not 0 < rho < 1:
            continue
        Ts = tk[k + 1] + b * rho / (1 - rho)
        if Ts - tk[k + 1] < RULE_LO * dx:
            break
        nvalid += 1
        if Ts - tk[k + 1] <= RULE_HI:
            kept.append(float(-2 * np.log(rho)))
    return kept, nvalid


import ell_collapse as ec  # noqa: E402
import numba  # noqa: E402

n = float(sys.argv[2])
prefix = sys.argv[3]
DX = float(opt("dx", "2e-4"))
WIDTH = float(opt("width", "0.75"))
tol = float(opt("tol", "0"))
cap = float(opt("cap", "inf"))
max_runs = int(opt("max_runs", "1000000"))
scan_only = "--scan_only" in sys.argv


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


meta = dict(n=n, D=n + 2, dx=DX, width=WIDTH, tol=tol, cap=cap, host=platform.node(),
            python=platform.python_version(), numpy=np.__version__, numba=numba.__version__,
            ell_collapse_sha256=sha(ec.__file__), s1b_evolve_sha256=sha(__file__))


def run(A, t_end=12.0):
    r = ec.make_grid(DX, 0.05, 30.0)
    chi, X, Pt = ec.initial_data(r, A, 3.0, WIDTH)
    l, L, Ne = 0, 0.0, n
    with np.errstate(divide="ignore"):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
    pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
    out = ec.evolve(r, chi, X, Pt, n, l, L, t_end, 0.3, 0.5, 0.9999, CDT, 7.0, 0.1, 1e9, 0.0, 1, pw, 6.0,
                    1e-3 * DX * 0.3, int(t_end / CDT) + 10, 0.0)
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
    log.write(json.dumps(dict(A=A, status=s, t=tt, peak=pk, run_wall=last, wall=time.time() - t0)) + "\n")
    log.flush()
    if s < 0:
        sys.exit(4)
    return s, tt, pk, cen


def stop():
    return nrun >= max_runs or time.time() - t0 + last > cap


lo = hi = None
best_sub = None
A = 0.05
while A < 200:
    if stop():
        capped = True
        break
    s, tt, pk, cen = step(A)
    print(f"scan A {A:.4g}: status {s}, t {tt:.3f}, peak {pk:.3f}, {last:.1f} s", flush=True)
    if s == 0:
        lo, best_sub = A, cen
    else:
        hi = A
        break
    A *= 2
if scan_only or capped:
    json.dump(dict(meta, A_lo=lo, A_hi=hi, n_runs=nrun, capped=capped, scan_only=scan_only,
                   wall=time.time() - t0), open(prefix + "_result.json", "w"))
    print(f"scan stopped: bracket [{lo}, {hi}], {nrun} runs, wall {time.time() - t0:.0f} s", flush=True)
    sys.exit(5 if capped and not scan_only else 0)
if lo is None or hi is None:
    print("no bracket", flush=True)
    sys.exit(3)
while tol <= 0 or (hi - lo) / hi > tol:
    if stop():
        capped = True
        break
    A = 0.5 * (lo + hi)
    if not lo < A < hi:  # the floating-point limit
        break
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
kept, nvb = rule_r(t, chi, DX)
print("rule R kept:", " ".join(f"{x:.4f}" for x in kept), "| valid triples before the stop:", nvb)
res = dict(meta, A_lo=lo, A_hi=hi, rel=(hi - lo) / hi, n_runs=nrun, capped=capped, n_extrema=int(len(tk)),
           delta_triples=[float(x) for x in est], n_valid=int(len(est)), n_valid_before_stop=nvb,
           ruleR_kept=kept, reading=float(np.mean(kept)) if kept else float("nan"), reading_rule="R",
           wall=time.time() - t0)
json.dump(res, open(prefix + "_result.json", "w"))
print(json.dumps(res), flush=True)
sys.exit(5 if capped else 0)
