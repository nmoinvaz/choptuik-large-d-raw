"""Is the f64 Newton step a descent direction of |F|^2 at a state? No Newton loop: one f64 step dz = -J_f64^-1 F, then the exact products J dz (double-double Solver.jvp).
    python descent_check.py STATE.npz OUT.json [--threads N] [--lams 1,0.0625,0.0009765625]
Reports: the merit slope g = F.(J dz) / |F|^2 (-1 for an exact step), |F + J dz|/|F| (max norm), by residual row class (centre, segment blocks, horizon, phase row) the
max and 2-norm of F and each class's share of F.(J dz), by unknown section (centre, valley nodes, other nodes, horizon, Delta) |dz| and the share of F.(J dz) that
section's part of dz gives, and the measured |F(z + lam dz)|_2 against the linear model sqrt(|F + lam J dz|_2^2).
held unknowns: from the meta (kfreeze, match_node); none when both are None. Control: dz -> -dz must flip the sign of g (exit 1 otherwise)."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import dd_axpy, load, newton_step

A = sys.argv
state, out = A[1], A[2]
thr = int(A[A.index("--threads") + 1]) if "--threads" in A else 14
lams = [float(x) for x in A[A.index("--lams") + 1].split(",")] if "--lams" in A else [1.0, 1 / 16, 1 / 1024] + [2.0 ** -k for k in (14, 18, 22, 26)]
t0 = time.time()
def log(m): print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)

zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
M, D, K = int(meta["M"]), float(meta["D"]), len(meta["nodes"])
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, log)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s
held = dict(kfreeze=meta.get("kfreeze"), match_node=meta.get("match_node"))
log(f"{os.path.basename(state)} M {M} D {D} K {K} held {held}; unknowns {len(zh)}")
dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64")
dh, dl, Fh, Fl = (np.asarray(x) for x in (dh, dl, Fh, Fl))
log(f"f64 step done: t_call {info['t_call']:.0f} s, pivots {pmin:.2e}..{pmax:.2e}")
F, dz = Fh + Fl, dh + dl
np.savez(out[:-5] + "_dz.npz", dh=dh, dl=dl, Fh=Fh, Fl=Fl)   # the step, to rerun the line search without the 1 ks factorization
nF2 = float(F @ F)
def jv(vh, vl):
    a, b = s.jvp(zh, zl, np.ascontiguousarray(vh), np.ascontiguousarray(vl))[:2]
    return np.asarray(a) + np.asarray(b)
Jdz = jv(dh, dl)
g = float(F @ Jdz) / nF2
lin = np.abs(F + Jdz).max() / np.abs(F).max()
log(f"|F|_2 {nF2 ** .5:.4e}, max {np.abs(F).max():.4e}; |dz| {np.linalg.norm(dz):.4e}; slope F.J dz/|F|^2 {g:+.5f}; |F + J dz|/|F| (max) {lin:.4f}")
res = dict(state=os.path.basename(state), D=D, M=M, K=K, held=held, F_max=float(np.abs(F).max()), F_2=nF2 ** .5, dz_2=float(np.linalg.norm(dz)),
           slope=g, lin_ratio_max=lin, pivots=[pmin, pmax], t_step=info["t_call"])
# rows by class
rows = {"centre": slice(0, 4 * M)}
for b in range(1, K):
    rows[f"seg {b}"] = slice(4 * b * M, 4 * (b + 1) * M)
rows["horizon"] = slice(4 * K * M, 4 * (K + 1) * M)
rows["phase"] = slice(4 * (K + 1) * M, 4 * (K + 1) * M + 1)
res["rows"] = {k: dict(max=float(np.abs(F[v]).max()), two=float(np.linalg.norm(F[v])), share_slope=float(F[v] @ Jdz[v]) / nF2) for k, v in rows.items()}
# unknown sections: z layout centre 2M, K node blocks of 4M, horizon 2M, Delta
b0 = meta["nodes"].index(meta["valley"][0])
secs = {"centre": slice(0, 2 * M), "valley nodes": np.r_[2 * M + 4 * M * b0:2 * M + 4 * M * (b0 + 2)],
        "horizon": slice(2 * M + 4 * M * K, 4 * M * (K + 1)), "Delta": slice(4 * M * (K + 1), 4 * M * (K + 1) + 1)}
other = np.ones(len(zh), bool)
for v in secs.values():
    other[v] = False
secs["other nodes"] = np.flatnonzero(other)
res["sections"] = {}
for k, v in secs.items():
    ph = np.zeros_like(dh); pl = np.zeros_like(dl); ph[v] = dh[v]; pl[v] = dl[v]
    Jp = jv(ph, pl)
    res["sections"][k] = dict(n=int(np.size(np.arange(len(zh))[v])), dz_2=float(np.linalg.norm((ph + pl))), share_slope=float(F @ Jp) / nF2)
    log(f"section {k}: |dz| {res['sections'][k]['dz_2']:.3e}, share of the slope {res['sections'][k]['share_slope']:+.5f}")
res["sum_sections"] = sum(x["share_slope"] for x in res["sections"].values())
for k, v in res["rows"].items():
    if abs(v["share_slope"]) > 0.02 or v["max"] > 0.2 * res["F_max"]:
        log(f"rows {k}: F max {v['max']:.3e}, 2-norm {v['two']:.3e}, share {v['share_slope']:+.4f}")
# line search: the measured merit against the linear model
res["lam"] = []
for lam in lams:
    th, tl = dd_axpy(lam, dh, dl, zh, zl)
    Th, Tl = s.residual(th, tl)
    m = float(np.linalg.norm(np.asarray(Th) + np.asarray(Tl)))
    lm = float(np.linalg.norm(F + lam * Jdz))
    res["lam"].append(dict(lam=lam, measured_2=m, linear_2=lm, F_2=nF2 ** .5))
    log(f"lam {lam:.6g}: |F(z + lam dz)|_2 {m:.6e}, linear model {lm:.6e}, |F|_2 {nF2 ** .5:.6e}")
# control: the reversed step must flip the slope
gm = float(F @ jv(-dh, -dl)) / nF2
res["control_reversed_slope"] = gm
ok = abs(gm + g) < 1e-9 * max(1.0, abs(g)) and abs(g) > 0
log(f"control: slope of -dz {gm:+.5f} (must be {-g:+.5f}): {'ok' if ok else 'FAIL'}; wall {time.time() - t0:.0f} s")
json.dump(res, open(out, "w"), indent=1)
sys.exit(0 if ok else 1)
