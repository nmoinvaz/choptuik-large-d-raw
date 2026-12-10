"""Which engine loses sigma_7 and sigma_8 of T81 conv_pin7 (D 72.8, M 32): the Ritz values of each engine's basis by
several eigensolvers on the same Gram matrix, and by SVDs that form no Gram matrix. Run from hp/ of the PR 6 worktree
(with run_with_driver.py for its driver): python3 sigma_diag.py"""
import mpmath as mp
import numpy as np
from hpkernel import driver as drv
import subspace_check as C

mp.mp.dps = 40
z, meta = drv.load_q(C.QD_STATE)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta["kt"], kc=meta["kc"], ks=meta["ks"],
                    segs=meta.get("segs"), threads=4, kfreeze=meta.get("kfreeze"))
if not meta.get("segs"):
    s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
s.newton_q(*z)
w, iters = 8, 8
_, ref = s.weak_subspace(w + 4, 3 * iters, seed=7, lu="qd")
ref = np.asarray(ref)
Vp = drv.weak_subspace_q(s, w, iters=iters, engine="py")
Xr, sr = s.weak_subspace(w, iters, seed=1, lu="qd")
Xr, sr = np.asarray(Xr), np.asarray(sr)
zero = np.zeros(Vp.shape[0])


def tsolve(V):
    """J^-T V with the quad-double LU (hi + lo)"""
    Y = np.empty_like(V)
    for j in range(V.shape[1]):
        y = s.qlu_solve(np.ascontiguousarray(V[:, j]), zero, zero, zero, transpose=True)
        Y[:, j] = np.asarray(y[0]) + np.asarray(y[1])
    return Y


def mp_eig(H):
    """sigma ascending from the eigenvalues of the f64 matrix H, in 40 digits"""
    ev = mp.eigsy(mp.matrix(((H + H.T) / 2).tolist()))[0]
    return np.array(sorted([float(1 / mp.sqrt(e)) for e in ev]))


def mp_svd(Y):
    """sigma ascending from the singular values of the f64 matrix Y (1 / s), in 40 digits"""
    sv = mp.svd_r(mp.matrix(Y.tolist()), compute_uv=False)
    return np.array(sorted([float(1 / x) for x in sv]))


def show(name, sig):
    rel = np.abs(sig[:w] - ref[:w]) / ref[:w]
    print(f"{name:34s} sigma_7 {sig[6]:.12e} sigma_8 {sig[7]:.12e}  rel to ref: 7 {rel[6]:.2e} 8 {rel[7]:.2e}, "
          f"max over 1..6 {rel[:6].max():.2e}", flush=True)


print(f"ref (rust, w {w + 4}, {3 * iters} iters): sigma_1 {ref[0]:.6e}, sigma_7 {ref[6]:.12e}, sigma_8 {ref[7]:.12e}")
show("rust Solver.weak_subspace", sr)
for name, V in (("py basis", Vp), ("rust basis", Xr)):
    Q = np.linalg.qr(V)[0]
    H = Q.T @ C.qd_apply(s, Q)
    ev = np.linalg.eigh((H + H.T) / 2)[0]
    show(f"{name}: f64 eigh of Gram", np.sort(1 / np.sqrt(ev)))
    show(f"{name}: mp eigh of the f64 Gram", mp_eig(H))
    Y = tsolve(Q)
    show(f"{name}: f64 SVD of J^-T Q (no Gram)", np.sort(1 / np.linalg.svd(Y, compute_uv=False)))
    show(f"{name}: mp SVD of J^-T Q (no Gram)", mp_svd(Y))
    d = np.sqrt(np.abs(np.diag(H)))
    A = H / np.outer(d, d)
    print(f"{name}: Gram's diagonal 1/sqrt {np.sort(1 / d)[[0, 6, 7]]}, scaled Gram's condition {np.linalg.cond(A):.3e}")
