#!/usr/bin/env python3
"""b3_diag3.py OUT.json STATE.npz KF PLANT THREADS [--steps N] [--w W] [--weak-only]: replays qd_window's kf polish (newton_qd, ls "dz") from the
state with PLANT added to Delta, and at every iterate records what the acceptance rule saw, for every trial lam = 1, 1/2, ... up to the first
accepted one (as newton_qd stops) or the last (stalled):
  - the iterate: max |F|, the max-norm of the correction (leading part), the pivots, and the W weakest right singular directions (Rayleigh-Ritz as
    hpkernel.driver.junk_subspace_q: sigma, |Delta component|), with the share of the correction in them (max norm and 2-norm of its projection)
  - each trial: max |F|, 2-norm ratio of F, the Armijo test of ls "F", max |dz| ratio (the rule of ls "dz"), the ratio of the same correction
    with the weak Delta-free directions of the iterate removed, the Delta part of the correction.
--weak-only: the first block only (no trials). Control: its lam sequence and F_new must reproduce the polish's record (--rec REC.jsonl).
--path=F: accept the first lam whose trial passes ls "F" (finite, Armijo on the 2-norm of F, finite Newton step there) and follow that path, as
newton_qd(ls="F") does; default dz. --noweak skips the weak-direction block (needed only for the spectra). --ref=ROOT.npz records, per iterate, the
exact Delta(iterate) - Delta(ROOT), and --ref_shift=X adds X to the reference's Delta (the control that must make B3 miss).
Run from ~/Source/choptuik-1198/hp with the venv's python (it imports hpkernel from there)."""
import json
import os
import sys
import time
from fractions import Fraction

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from hpkernel.driver import load_q, make_solver, qd_axpy, qmax, weak_subspace_q  # noqa: E402

out, path, kf, plant, threads = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
opt = dict(a.lstrip("-").split("=", 1) if "=" in a else (a.lstrip("-"), "1") for a in sys.argv[6:])
steps, W, weak_only = int(opt.get("steps", 7)), int(opt.get("w", 8)), "weak-only" in opt
PATH, NOWEAK = opt.get("path", "dz"), "noweak" in opt
assert PATH in ("dz", "F")
DELTA_MAX = 1e-2    # newton_qd's delta_max: a weak direction below it is Delta-free ("junk")
z, m = load_q(path)
z = [np.ascontiguousarray(p) for p in z]
v = sum(Fraction(float(p[-1])) for p in z) + Fraction(plant)
for p in z:
    p[-1] = float(v)
    v -= Fraction(float(p[-1]))
D, M = float(m["D"]), int(m["M"])
s = make_solver(D, M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=threads, kfreeze=kf)
s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
L = s.size
zero = np.zeros(L)
rec = dict(path=path, D=D, kfreeze=kf, plant=plant, L=L, iters=[])
t0 = time.time()


def weak(W):
    """Rayleigh-Ritz on the W weakest right singular directions of the Jacobian whose LU the last newton_q stored"""
    V = weak_subspace_q(s, W)
    Wm = np.empty_like(V)
    for j in range(V.shape[1]):
        y = s.qlu_solve(np.ascontiguousarray(V[:, j]), zero, zero, zero, transpose=True)
        x = s.qlu_solve(*(np.ascontiguousarray(np.asarray(p)) for p in y))
        Wm[:, j] = np.asarray(x[0]) + np.asarray(x[1])
    H = V.T @ Wm
    ev, U = np.linalg.eigh((H + H.T) / 2)
    X = V @ U
    X /= np.linalg.norm(X, axis=0)
    sig = 1 / np.sqrt(np.maximum(ev, 1e-300))
    order = np.argsort(sig)
    return X[:, order], sig[order]


def exact_delta(zz):
    return sum(Fraction(float(p[-1])) for p in zz)


ref_delta = None
if "ref" in opt:
    ref_delta = exact_delta(load_q(opt["ref"])[0]) + Fraction(float(opt.get("ref_shift", 0.0)))


def vec(d):
    return np.asarray(d[0]) + np.asarray(d[1])


def n2f(st):
    return float(np.linalg.norm(np.asarray(st[4]) + np.asarray(st[5])))


st = s.newton_q(*z)
for it in range(steps):
    d = st[:4]
    dv = vec(d)
    nd, nf, n2 = float(np.abs(d[0]).max()), qmax(st[4:6]), n2f(st)
    if NOWEAK:
        X, sig = np.zeros((L, 0)), np.zeros(0)
    else:
        X, sig = weak(W)
    free = np.abs(X[-1, :]) < DELTA_MAX
    c = X.T @ dv
    Pf = X[:, free] @ c[free] if free.any() else np.zeros(L)
    blk = dict(it=it, F=nf, dz=nd, dDelta=float(d[0][-1] + d[1][-1]), piv=[float(st[6]), float(st[7])],
               sigma=[float(x) for x in sig], delta_comp=[float(x) for x in np.abs(X[-1, :])], free=[bool(f) for f in free],
               proj=[float(x) for x in c], free_share_max=float(np.abs(Pf).max() / max(np.abs(dv).max(), 1e-300)),
               free_share_2=float(np.linalg.norm(Pf) / max(np.linalg.norm(dv), 1e-300)),
               free_delta_part=float(Pf[-1]), t=round(time.time() - t0))
    if ref_delta is not None:
        blk["Delta_minus_ref"] = float(exact_delta(z) - ref_delta)
    print(json.dumps({k: blk[k] for k in ("it", "F", "dz", "dDelta", "piv", "free_share_max", "free_share_2", "t", "Delta_minus_ref") if k in blk}), flush=True)
    print("   sigma", " ".join(f"{x:.2e}" for x in sig[:W]), "| |Delta comp|", " ".join(f"{x:.1e}" for x in np.abs(X[-1, :])), flush=True)
    rec["iters"].append(blk)
    json.dump(rec, open(out, "w"), indent=1)
    if weak_only or nf <= 1e-50:
        break
    nproj = float(np.abs(dv - Pf).max())
    lam, blk["trials"], acc = 1.0, [], None
    for _ in range(9):
        zt = qd_axpy(lam, *d, *z)
        Ft = s.residual_q(*zt)
        n2t = float(np.linalg.norm(np.asarray(Ft[0]) + np.asarray(Ft[1])))
        t = dict(lam=lam, F_residual=qmax(Ft), n2_ratio=n2t / n2, armijo=bool(np.isfinite(n2t) and n2t <= (1 - 1e-4 * lam) * n2))
        try:
            stt = s.newton_q(*zt)
            dt = vec(stt[:4])
            Pt = X[:, free] @ (X[:, free].T @ dt) if free.any() else np.zeros(L)
            t.update(dz=float(np.abs(stt[0]).max()), ratio_dz=float(np.abs(stt[0]).max()) / nd, F=qmax(stt[4:6]),
                     ratio_proj=float(np.abs(dt - Pt).max()) / nproj if nproj > 0 else None,
                     free_part_ratio=float(np.abs(Pt).max()) / max(float(np.abs(Pf).max()), 1e-300),
                     dDelta=float(stt[0][-1] + stt[1][-1]),
                     accepted=bool(np.isfinite(stt[0]).all() and np.isfinite(stt[4]).all()
                                   and ((t["armijo"]) if PATH == "F" else
                                        (float(np.abs(stt[0]).max()) < nd or qmax(stt[4:6]) <= 1e-50))))
        except ValueError as e:
            t.update(exception=repr(e), accepted=False)
        blk["trials"].append(t)
        print("  ", json.dumps({k: (round(x, 6) if isinstance(x, float) and abs(x) > 1e-3 else x) for k, x in t.items()}), f"{time.time() - t0:.0f} s", flush=True)
        json.dump(rec, open(out, "w"), indent=1)
        if t["accepted"]:
            acc = (lam, zt, stt)
            break
        lam *= 0.5
    if acc is None:
        blk["stalled"] = True
        print("   stalled: no trial accepted", flush=True)
        json.dump(rec, open(out, "w"), indent=1)
        break
    blk["lam"], z, st = acc[0], acc[1], acc[2]
    blk["F_new"], blk["dz_new"] = qmax(st[4:6]), float(np.abs(st[0]).max())
    json.dump(rec, open(out, "w"), indent=1)
