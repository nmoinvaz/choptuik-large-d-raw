"""subspace_check's cases taken apart: the reference singular values and gaps, each k's bound, and the sine of the
largest principal angle between the two engines' k weakest Ritz vectors measured two ways: sqrt(1 - c_min^2) as the
check does (an f64 floor of about 1e-8) and ||(I - Qa Qa^T) Qb||_2 (accurate down to about 1e-16).
Run from hp/ of the PR 6 worktree: python3 subspace_diag.py [dd,qd]"""
import sys
import numpy as np
from hpkernel import driver as drv
import subspace_check as C


def sine_proj(A, B):
    qa, qb = np.linalg.qr(A)[0], np.linalg.qr(B)[0]
    return float(np.linalg.norm(qb - qa @ (qa.T @ qb), 2))


w, iters = 8, 8
for name in (sys.argv[1] if len(sys.argv) > 1 else "dd,qd").split(","):
    if name == "dd":
        zh, zl, meta = drv.load(C.DD_STATE)
        z = (zh, zl)
    else:
        z, meta = drv.load_q(C.QD_STATE)
    s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta["kt"], kc=meta["kc"], ks=meta["ks"],
                        segs=meta.get("segs"), threads=4, kfreeze=meta.get("kfreeze"))
    if not meta.get("segs"):
        s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
    if name == "dd":
        s.newton(*z)
        weak, apply = drv.weak_subspace, lambda V: drv._normal_solve(s, V)  # noqa: E731
    else:
        s.newton_q(*z)
        weak, apply = drv.weak_subspace_q, lambda V: C.qd_apply(s, V)  # noqa: E731
    Vp = weak(s, w, iters=iters, engine="py")
    sp, Xp = C.ritz(Vp, apply)
    Xr = np.asarray(weak(s, w, iters=iters, engine="rust"))
    _, sr = s.weak_subspace(w, iters, seed=1, lu=name)
    _, ref = s.weak_subspace(w + 4, 3 * iters, seed=7, lu=name)
    sr, ref = np.asarray(sr), np.asarray(ref)
    print(f"{name}: n {len(Xp)}, reference sigma_1..{w + 4}: " + " ".join(f"{x:.6e}" for x in ref))
    print(f"{name}: py sigma " + " ".join(f"{x:.9e}" for x in sp))
    print(f"{name}: rs sigma " + " ".join(f"{x:.9e}" for x in sr))
    for k in range(1, w + 1):
        gap = min(1.0, (ref[k] - ref[k - 1]) / ref[k])
        b = 10 * np.sqrt(len(Xp)) * (ref[k - 1] / ref[w]) ** (2 * iters) / max(gap, 1e-300) + 1e-10
        rel = float(np.max(np.abs(sp[:k] - sr[:k]) / sr[:k]))
        print(f"{name} k {k}: gap {gap:.3e}, bound {b:.2e}, (sigma_k/sigma_1)^2 {(ref[k - 1] / ref[0]) ** 2:.2e}, "
              f"sine check {C.max_sine(Xp[:, :k], Xr[:, :k]):.2e}, sine proj {sine_proj(Xp[:, :k], Xr[:, :k]):.2e}, "
              f"sigma rel {rel:.2e}", flush=True)
