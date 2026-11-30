"""#1129 scratch: the factored A_0 Jacobian's smallest singular values and their subspaces at a converged factored
state, by block power iteration on J^-1 through the octo-double LU of newton_s: W = orth(J^-T V), Z = J^-1 W,
V = orth(Z), --it times from k random columns (seed 1129). The singular values s_i of the last Z are 1/sigma_i for
the k smallest sigma_i of J (exact once the subspace has converged; the change between the last two iterations is
printed). Right singular vectors: Z's left ones; left singular vectors: W times Z's right ones. Prints sigma_i, the
Delta component and the block content of each, and saves sigma, V, U, z to OUT.npz.
Usage: t_sub.py FACT.npz OUT.npz [k] [it]"""
import sys
import time
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
print("kernel", kernel_report(), flush=True)
z8, mt = load_o(sys.argv[1])
k = int(sys.argv[3]) if len(sys.argv) > 3 else 64
nit = int(sys.argv[4]) if len(sys.argv) > 4 else 4
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=int(mt["ks"]), threads=2,
                         kfreeze=mt["kfreeze"], segs=None, mob=float(mt["hmob"]))
s.set_two_pi(int(mt["two_pi"]))
s.set_freeze_m(int(mt["freeze_m"]))
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
Z7 = [np.zeros(L)] * 7
def sol(B, tr):
    return np.array([np.asarray(s.olu_solve([np.ascontiguousarray(b)] + Z7, tr)[0]) for b in B.T]).T
t0 = time.time()
_, F, pmin, pmax = s.newton_s(list(z), 0)
nF = float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())
print(f"D {mt['D_str']} M {M} L {L} kfreeze {mt['kfreeze']} freeze_m {mt['freeze_m']} two_pi {mt['two_pi']}: max |F| "
      f"{nF:.3e}; pivots {pmin:.3e} .. {pmax:.3e}; newton_s {time.time() - t0:.0f} s; k {k}, iterations {nit}", flush=True)
rng = np.random.default_rng(1129)
V = np.linalg.qr(rng.standard_normal((L, k)))[0]
prev = None
for it in range(nit):
    W = np.linalg.qr(sol(V, True))[0]
    Zm = sol(W, False)
    Ul, sv, Vt = np.linalg.svd(Zm, full_matrices=False)
    V = Ul
    sig = 1.0 / sv
    ch = float(np.max(np.abs(np.log10(sig / prev)))) if prev is not None else float("nan")
    print(f"  it {it}: sigma_1 {sig[0]:.3e}, sigma_{k // 2} {sig[k // 2 - 1]:.3e}, sigma_{k} {sig[-1]:.3e}; max change "
          f"in log10 sigma {ch:.2e}", flush=True)
    prev = sig
U = W @ Vt.T
o = 2 * M
blk = dict(p1=slice(0, M), c0=slice(M, 2 * M), p=slice(o, o + M), m=slice(o + M, o + 2 * M), c=slice(o + 2 * M, 5 * M),
           mh=slice(5 * M, 6 * M))
rblk = dict(cp=slice(0, M), cm=slice(M, 2 * M), cc=slice(2 * M, 3 * M), hp=slice(3 * M, 4 * M), hm=slice(4 * M, 5 * M),
            hc=slice(5 * M, 6 * M))
def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-300))
print("  i  sigma       v_Delta    cos(p,m)  |v| by block p1 c0 p m c mh            |u| by row block cp cm cc hp hm hc"
      "   cos(u_cp,u_cm)  top harmonic of v_p", flush=True)
for i in range(k):
    v, u = V[:, i], U[:, i]
    vb = " ".join(f"{np.linalg.norm(v[b]):.1e}" for b in blk.values())
    ub = " ".join(f"{np.linalg.norm(u[b]):.1e}" for b in rblk.values())
    hv = int(np.argmax(np.abs(v[blk['p']])))
    print(f"  {i:2d} {sig[i]:.3e} {v[-1]:+.2e} {cos(v[blk['p']], v[blk['m']]):+.4f}  {vb}  {ub}  "
          f"{cos(u[rblk['cp']], u[rblk['cm']]):+.4f}  {hv}", flush=True)
np.savez(sys.argv[2], sigma=sig, V=V, U=U, Vt=Vt)
