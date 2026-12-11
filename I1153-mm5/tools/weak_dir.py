"""The weakest right singular directions of the Jacobian at a state (hpkernel.driver.weak_subspace on the f64 LU of one newton_step), where they live, and F's overlap with them.
    python weak_dir.py STATE.npz OUT.json [--w 4] [--iters 24] [--threads N] [--mutate]
No Newton loop. x_j: Ritz vectors of (J^T J)^-1 on the subspace, sigma_j = 1/sqrt(ev) (LU's f64 J); the exact |J x_j| by double-double Solver.jvp; u_j = J x_j / |J x_j|.
Reported: sigma_j both ways, F.u_j / |F|, the step's dz.x_j against -F.u_j / sigma_j, the share of |x_j|^2 per section and per field block, the harmonic spectrum of the centre blocks
(k of the 2M-point parity extension, as band_tail.py), x_j's Delta component. Controls: |J x_j| (double-double jvp, a path that shares no code with the LU solves) against sigma_j of the LU, within 3x; a random unit vector's |J r| >= 100 sigma_1;
--mutate replaces x_1 by a random unit vector before them, which must exit 1. No dense SVD check: the nh chart's h, hp need M >= 192 to pass set_tilt after resampling down (M 160 fails), too big for a dense SVD here."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load, newton_step, weak_subspace, _normal_solve

A = sys.argv
state, out = A[1], A[2]
arg = lambda k, d: type(d)(A[A.index(k) + 1]) if k in A else d
thr, w, iters = arg("--threads", 14), arg("--w", 4), arg("--iters", 24)
mutate = "--mutate" in A
dense, kfz = "--dense" in A, arg("--kfreeze", 0)   # --dense: dense f64 Jacobian (needs HP_DENSE_M_MAX >= M; 14.8 GB at M 512); --kfreeze K: p1 harmonics above K pinned (block storage refuses it)
t0 = time.time()
def log(m): print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)

zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
M, D, K = int(meta["M"]), float(meta["D"]), len(meta["nodes"])
if kfz:
    meta["kfreeze"] = kfz
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, log)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s
if arg("--plan", "stored") == "asked":   # every segment on the plan the kernel asks for (order k7); the default keeps the state's stored plan outside the valley
    stored_steps = sum(len(g) - 1 for g in ch.segs)
    r0 = s.residual(zh, zl); F0 = np.asarray(r0[0]) + np.asarray(r0[1])
    plan = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
    s.set_segs(plan); ch.segs = plan
    r1 = s.residual(zh, zl); F1 = np.asarray(r1[0]) + np.asarray(r1[1])
    log(f"plan asked for every segment: {stored_steps} -> {sum(len(g) - 1 for g in plan)} steps; |F|_2 stored plan {np.linalg.norm(F0[np.isfinite(F0)]):.4e} (non-finite {int((~np.isfinite(F0)).sum())}), asked plan {np.linalg.norm(F1[np.isfinite(F1)]):.4e} (non-finite {int((~np.isfinite(F1)).sum())})")
n = len(zh)
log(f"{os.path.basename(state)} M {M} D {D} K {K} unknowns {n}; kfreeze {meta.get('kfreeze')}, dense {dense}")
dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64", mixed=dict(block=False) if dense else None)
F, dz = np.asarray(Fh) + np.asarray(Fl), np.asarray(dh) + np.asarray(dl)
nF = float(np.linalg.norm(F))
log(f"step timing (s): " + " ".join(f"{k} {info[k]:.0f}" for k in ("t_call", "t_res", "t_jac", "t_fill", "t_lu", "t_solve")))
log(f"f64 step done: t_call {info['t_call']:.0f} s, pivots {pmin:.2e}..{pmax:.2e}, |F|_2 {nF:.4e}, |dz| {np.linalg.norm(dz):.4e}")
jv = lambda v: np.asarray((lambda r: np.asarray(r[0]) + np.asarray(r[1]))(s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))[:2]))

def ritz(V):
    W = _normal_solve(s, V)
    H = V.T @ W
    ev, U = np.linalg.eigh((H + H.T) / 2)
    return V @ U[:, ::-1], 1 / np.sqrt(np.maximum(ev[::-1], 1e-300))
V8 = weak_subspace(s, w, iters=8)
X8, sig8 = ritz(V8)
X, sig = ritz(weak_subspace(s, w, iters=iters))
log(f"sigma after 8 iterations {np.array2string(sig8, precision=3)}; after {iters}: {np.array2string(sig, precision=3)}")
res = dict(state=os.path.basename(state), M=M, D=D, K=K, n=n, F_2=nF, dz_2=float(np.linalg.norm(dz)), pivots=[pmin, pmax], sigma_lu=list(map(float, sig)),
           sigma_lu_8=list(map(float, sig8)), w=w, iters=iters)
if mutate:
    X[:, 0] = np.random.default_rng(9).standard_normal(n); X[:, 0] /= np.linalg.norm(X[:, 0])
JX = np.array([jv(X[:, j]) for j in range(w)]).T
sig_ex = np.linalg.norm(JX, axis=0)
U = JX / sig_ex
c = U.T @ F
a = X.T @ dz
res.update(sigma_exact=list(map(float, sig_ex)), F_dot_u=list(map(float, c)), F_dot_u_over_F=list(map(float, c / nF)), dz_dot_x=list(map(float, a)),
           dz_dot_x_pred=list(map(float, -c / sig_ex)), span_frac=float((a ** 2).sum() / (dz @ dz)))
log(f"sigma exact |J x_j|: {np.array2string(sig_ex, precision=3)}; F.u_j/|F|: {np.array2string(c / nF, precision=3)}")
log(f"dz.x_j: {np.array2string(a, precision=3)}; predicted -F.u_j/sigma_exact: {np.array2string(-c / sig_ex, precision=3)}; span fraction of |dz|^2 {res['span_frac']:.6f}")

# where x_j lives
nb = 4 * (K + 1)
par = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
def blk(v, j): return v[j * M:(j + 1) * M]
def amps(v, odd):
    full = np.r_[v, -v] if odd else np.r_[v, v]
    return np.abs(np.fft.rfft(full)) / len(full)
res["where"] = []
for j in range(w):
    x = X[:, j]
    e = x * x
    sec = dict(centre=float(e[:2 * M].sum()), nodes=float(e[2 * M:4 * M * (K + 1) - 2 * M].sum()), horizon=float(e[4 * M * (K + 1) - 2 * M:-1].sum()), Delta=float(e[-1]))
    bl = sorted(((float(e[b * M:(b + 1) * M].sum()), b) for b in range(nb)), reverse=True)[:4]
    names = lambda b: ("centre" if b < 2 else "horizon" if b >= nb - 2 else f"node {(b - 2) // 4} comp {(b - 2) % 4}") + f" ({par[b]})"
    E = np.zeros(M + 1)
    for b in (0, 1):
        E += amps(blk(x, b), par[b] == "odd") ** 2
    Ec = np.cumsum(E) / E.sum()
    q = [int(np.searchsorted(Ec, p)) for p in (0.1, 0.5, 0.9)]
    ktop = [int(k) for k in np.argsort(E)[::-1][:6]]
    kfrac = float(E[int(np.ceil(0.9375 * M)):].sum() / E.sum())
    d = dict(j=j, sections=sec, top_blocks=[(names(b), sh) for sh, b in bl], centre_k_quantiles_10_50_90=q, centre_top_k=ktop, centre_energy_k_ge_0p9375M=kfrac,
             centre_odd_share=float((amps(blk(x, 0), True) ** 2).sum() / E.sum()))
    res["where"].append(d)
    log(f"x_{j}: sections {{{', '.join(f'{k} {v:.4f}' for k, v in sec.items())}}}; blocks {[(nm, round(sh, 3)) for nm, sh in d['top_blocks']]}; centre k at 10/50/90% {q}, "
        f"top k {ktop}, energy at k >= 0.9375 M {kfrac:.3f}; Delta comp {x[-1]:.2e}")
np.savez(out[:-5] + "_X.npz", X=X, sigma_lu=sig, sigma_exact=sig_ex, F_dot_u=c, dz=dz, F=F, M=M, K=K)
# controls
ok = True
rr = np.random.default_rng(5).standard_normal(n); rr /= np.linalg.norm(rr)
Jr = float(np.linalg.norm(jv(rr)))
res["random_Jr"] = Jr
c1 = Jr >= 100 * sig_ex[0]
c2 = bool(np.all(np.abs(np.log(sig_ex / sig)) < np.log(3)))
res["controls"] = dict(random_ge_100_sigma1=bool(c1), sigma_exact_within_3x_of_lu=c2)
log(f"control (b) |J r| {Jr:.3e} vs 100 sigma_1 {100 * sig_ex[0]:.3e}: {'ok' if c1 else 'FAIL'}; control (a) exact |J x_j| within 3x of the LU's sigma_j: {'ok' if c2 else 'FAIL'}")
ok = ok and c1 and c2
res["wall_s"] = time.time() - t0
json.dump(res, open(out, "w"), indent=1)
log(f"wall {res['wall_s']:.0f} s; {'ok' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
