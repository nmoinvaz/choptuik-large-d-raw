import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
from multidouble import dd_add, dd_norm
import complexd_check as cc
import complexd as cd
W = os.path.expanduser("~/Source/i1236-dh370-work/s7")
s, zh, zl = cc.fixture(32, W)
d = np.load(f"{W}/complexd_cstate_M32_eta0.01.npz")
ch, cl = d["zh"], d["zl"]
eta, N, M = 0.01, 5, 32
print("state |F|", float(dd_norm(*s.residual_c(ch, cl, eta, 0.0))), flush=True)
s.factor_c(ch, cl, eta, 0.0)
Rh, Rl, nr = cd.coefficients_c(s, ch, cl, (eta, 0.0), N, 0)
Ih, Il, ni = cd.coefficients_c(s, ch, cl, (eta, 0.0), N, 1)
bl, tail = cd.blocks(s, M)
for k in range(1, N + 1):
    rh, rl = cd.rotate(Rh[k], Rl[k], s, M, k)
    e = cc.rel(Ih[k], Il[k], rh, rl)
    dh, dl = dd_add(Ih[k], Il[k], -np.asarray(rh), -np.asarray(rl))
    dn = np.abs(np.asarray(dh))
    where = int(dn.argmax())
    blk = next(i for i, (a, b) in enumerate(bl) if a <= where < b) if where < tail else "tail"
    print(f"k {k}: |z_k| {nr[k]:.3e}, rel diff {e:.3e}, max abs diff {dn.max():.2e} at {where} (block {blk}), max|z_k| {np.abs(Rh[k]).max():.2e}", flush=True)
# jets at order 1: F_1 in both directions
Hr, Lr = s.residual_jet_c([np.asarray(ch)], [np.asarray(cl)], 2, eta, 0.0, 0, 0)
Hi, Li = s.residual_jet_c([np.asarray(ch)], [np.asarray(cl)], 2, eta, 0.0, 1, 0)
rh, rl = cd.rotate(Hr[1], Lr[1], s, M, 1)
print(f"F_1 jets: rel diff {cc.rel(Hi[1], Li[1], rh, rl):.3e}, |F_1| {float(dd_norm(Hr[1], Lr[1])):.3e}", flush=True)
# amplification of a 1e-32 relative perturbation of the right-hand side through the stored LU
rng = np.random.default_rng(1)
bh, bl2 = -np.asarray(Hr[1]), -np.asarray(Lr[1])
x0h, x0l = s.lu_solve(bh, bl2)
pert = bh * (1 + 1e-32 * rng.standard_normal(bh.shape))
x1h, x1l = s.lu_solve(pert, bl2)
print(f"LU solve: rhs perturbed by 1e-32 relative -> solution relative change {cc.rel(x1h, x1l, x0h, x0l):.3e}", flush=True)
