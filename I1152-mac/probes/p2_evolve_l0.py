#!/usr/bin/env python3
"""#1152 probe 2: can the repository's evolution code measure the echo period at low D? (feasibility, not the answer)

    python3 p2_evolve_l0.py REPO_MATTER_DIR n OUT_PREFIX [--tol=1e-12]      # bisection at D = n + 2, then Delta
    python3 p2_evolve_l0.py REPO_MATTER_DIR selftest                         # planted truth for the estimator

Calls solver/matter/ell_collapse.py's evolve() unchanged at l = 0. Its run() builds pw = (r^(n-1), r^(2l-1),
r^(n+2l-2), r^(2l-2), ...), whose r = 0 entries are infinite at l = 0 (r^-1) and for n < 2 (r^(n-2)); there they multiply
factors that vanish (K = r (X^2 + Pt^2) at l = 0, and L = 0), so every l = 0 run is NaN from its first step. This probe
sets those r = 0 entries to 0 and changes nothing else.

Bisection on the amplitude A of the Gaussian shell (r0 3, width 1) between dispersal (status 0) and a black hole
(status 1, or 2: the step collapsed with the lapse freezing outside a forming horizon; ell_bisect.py counts both as
collapse), to |A_hi - A_lo| / A < tol. Delta is read from the last subcritical run's central field chi(t, 0) in central
proper time t: successive extrema t_k of a DSS solution's central field are half a period apart in -ln(T* - t), so
(t_{k+1} - t_k) / (t_k - t_{k-1}) = exp(-Delta/2) whatever T* is. Each consecutive triple of extrema in the near-critical
phase gives one Delta; the median and the spread (min, max) are printed: an estimator range, not a bound.
Selftest: the estimator on chi = c0 + sin(2 pi (-ln(T* - t)) / Delta) sampled as the evolution samples it, Delta 3.4454
and 2.4849, must return each to 1e-3; the control (the signal's Delta scaled by 1.1) must miss by more than 0.1.
"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, sys.argv[1])
CDT = 1e-5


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


def selftest():
    ok = True
    t = np.arange(0, 3.0, CDT)
    for D_true in (3.4454, 2.4849):
        for scale, must in ((1.0, "hit"), (1.1, "miss")):
            Ts = 3.0 + 1e-6
            tau = -np.log(Ts - t)
            chi = 0.2 + np.sin(2 * np.pi * tau / (D_true * scale) + 0.3)
            sel = tau < 8.0  # about what a double-precision bisection reaches at D = 4
            tk, est = estimate(t[sel], chi[sel], tmin=Ts - np.exp(-1.0))
            med = float(np.median(est)) if len(est) else float("nan")
            good = abs(med - D_true) < 1e-3 if must == "hit" else abs(med - D_true) > 0.1
            ok &= good
            print(f"planted Delta {D_true} x {scale}: {len(est)} triples, median {med:.5f} -> "
                  f"{'PASS' if good else 'FAIL'} ({must})")
    print("selftest", "PASS" if ok else "FAIL")
    return ok


if sys.argv[2] == "selftest":
    sys.exit(0 if selftest() else 1)

import ell_collapse as ec  # noqa: E402

n = float(sys.argv[2])
prefix = sys.argv[3]
tol = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--tol=")), "1e-12"))


def run(A, t_end=12.0):
    r = ec.make_grid(4e-4, 0.05, 30.0)
    chi, X, Pt = ec.initial_data(r, A, 3.0, 1.0)
    l, L, Ne = 0, 0.0, n
    with np.errstate(divide="ignore"):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** Ne, r ** (Ne + 1)])
    pw[:, 0][~np.isfinite(pw[:, 0])] = 0.0
    out = ec.evolve(r, chi, X, Pt, n, l, L, t_end, 0.3, 0.5, 0.9999, CDT, 7.0, 0.1, 1e9, 0.0, 1, pw, 6.0,
                    1e-3 * 4e-4 * 0.3, int(t_end / CDT) + 10, 0.0)
    status, t, peak, central = out[0], out[1], out[2], out[3]
    if not np.isfinite(central[:, 2]).all():
        status = -1
    return int(status), float(t), float(peak), central


log = open(prefix + "_bisect.jsonl", "w")
t0 = time.time()
lo = hi = None
A = 0.05
while A < 200:
    s, tt, pk, _ = run(A)
    log.write(json.dumps(dict(A=A, status=s, t=tt, peak=pk, wall=time.time() - t0)) + "\n"); log.flush()
    print(f"scan A {A:.4g}: status {s}, t {tt:.3f}, peak {pk:.3f}", flush=True)
    if s < 0:
        sys.exit("NaN in the evolution")
    if s == 0:
        lo = A
    else:
        hi = A
        break
    A *= 2
if lo is None or hi is None:
    sys.exit("no bracket")
best_sub = None
while (hi - lo) / hi > tol:
    A = 0.5 * (lo + hi)
    s, tt, pk, cen = run(A)
    log.write(json.dumps(dict(A=A, status=s, t=tt, peak=pk, wall=time.time() - t0)) + "\n"); log.flush()
    if s < 0:
        sys.exit(f"NaN in the evolution at A {A!r}")
    if s == 0:
        lo, best_sub = A, cen
    else:
        hi = A
print(f"bracket [{lo!r}, {hi!r}], rel {(hi - lo) / hi:.2e}, wall {time.time() - t0:.0f} s", flush=True)
if best_sub is None:
    best_sub = run(lo)[3]
t, chi = best_sub[:, 0], best_sub[:, 2]
np.save(prefix + "_central_sub.npy", best_sub[:, [0, 2, 4]])
tk, est = estimate(t, chi)
print("extrema t_k:", " ".join(f"{x:.6f}" for x in tk[:40]))
print("Delta per triple:", " ".join(f"{x:.4f}" for x in est))
res = dict(n=n, D=n + 2, A_lo=lo, A_hi=hi, rel=(hi - lo) / hi, n_extrema=int(len(tk)),
           delta_triples=[float(x) for x in est], wall=time.time() - t0)
json.dump(res, open(prefix + "_result.json", "w"))
print(json.dumps(res))
