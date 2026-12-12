#!/usr/bin/env python3
"""The weakest singular directions of a planned state's Jacobian and F's share along them, no Newton iteration.
    python weak_check.py STATE.npz OUT.json [--threads=8] [--w=6] [--iters=12]
The block LU of newton_mixed (f64) is stored; driver.weak_subspace gives w right singular directions V (inverse subspace
iteration on (J^T J)^-1).  Rayleigh-Ritz in that subspace (H = V^T (J^T J)^-1 V) gives sigma_i = 1/sqrt(eig) and right vectors
v_i; the exact jvp (double-double) gives J v_i = sigma_i u_i, so u_i and its share |u_i . F| / |F|, the checks sigma_i = |J v_i|,
and v_i's norm per block of z (centre 2M, nodes 4M, horizon 2M, Delta)."""
import json
import sys
import time
import numpy as np
from hpkernel.driver import load, make_solver, weak_subspace, _normal_solve

A = sys.argv
state, out = A[1], A[2]
opt = lambda k, d: int(next((a.split("=", 1)[1] for a in A if a.startswith(k + "=")), d))
thr, w, iters = opt("--threads", 8), opt("--w", 6), opt("--iters", 12)
log = lambda m: print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)
zh, zl, m = load(state)
M = int(m["M"])
s = make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m["segs"], threads=thr)
n = len(zh)
Fh, Fl = s.residual(zh, zl)
F = np.asarray(Fh) + np.asarray(Fl)
nF = np.linalg.norm(F)
t = time.time()
s.newton_mixed(zh, zl)
log(f"{state.split('/')[-1]}: D {m['D']} M {M} L {n}, |F| {nF:.3e}; f64 LU stored in {time.time() - t:.0f} s")
t = time.time()
V = weak_subspace(s, w, iters=iters)
W = _normal_solve(s, V)
H = V.T @ W
ev, U = np.linalg.eigh((H + H.T) / 2)
X = V @ U
X /= np.linalg.norm(X, axis=0)
order = np.argsort(-ev)
sig = 1 / np.sqrt(np.maximum(ev[order], 1e-300))
X = X[:, order]
log(f"weak_subspace w {w}, {iters} iterations: {time.time() - t:.0f} s; Ritz sigmas {np.array2string(sig, precision=3)}")
bounds = [0, 2 * M] + [2 * M + 4 * M * (i + 1) for i in range((n - 1 - 4 * M * 0 - 2 * M - 2 * M) // (4 * M))]
bounds = sorted(set(bounds + [n - 1 - 2 * M, n - 1, n]))
res = dict(state=state.split("/")[-1], D=m["D"], M=M, F_2=float(nF), sigma_ritz=sig.tolist(), vectors=[])
cum = np.zeros(n)
for i in range(w):
    v = np.ascontiguousarray(X[:, i])
    r = s.jvp(zh, zl, v, np.zeros(n))[:2]
    Jv = np.asarray(r[0]) + np.asarray(r[1])
    sj = np.linalg.norm(Jv)
    u = Jv / sj
    share = float(abs(u @ F) / nF)
    cum += (u @ F) * u
    blocks = [float(np.linalg.norm(v[a:b])) for a, b in zip(bounds[:-1], bounds[1:])]
    top = sorted(range(len(blocks)), key=lambda j: -blocks[j])[:4]
    res["vectors"].append(dict(i=i, sigma_ritz=float(sig[i]), sigma_jvp=float(sj), share_u_F=share, delta_comp=float(v[-1]),
                               block_norms=blocks))
    log(f"v{i}: sigma Ritz {sig[i]:.3e}, |J v| {sj:.3e}; |u.F|/|F| {share:.3f}; v[Delta] {v[-1]:+.2e}; top blocks "
        + ", ".join(f"{j}:{blocks[j]:.2f}" for j in top) + f" (of {len(blocks)}: centre, nodes, horizon, Delta)")
res["cumulative_share"] = float(np.linalg.norm(cum) / nF)
res["block_bounds"] = bounds
log(f"F's share in the span of the first {w} left vectors: {res['cumulative_share']:.3f}")
json.dump(res, open(out, "w"), indent=1)
