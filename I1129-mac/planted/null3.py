"""#1129 scratch: the factored Jacobian's near-null pair at a converged factored state by inverse iteration, and the
near-null dimension. One newton_s (exact octo-double Jacobian and LU) at the state's settings, then
  g = J^-T e_Delta,  r = J^-1 g/|g|,  q = J^-T r/|r|   (r -> v_min, q -> u_min, each with sigma_min^-2 enhancement)
and X = J^-1 B, Y = J^-T B for 8 random B (seed 1129): the singular values of their normalized columns count the
near-null directions (one large value per direction). Saves d (Newton step), g, and inv_d = r, inv_g = q.
Usage: t_null3.py FACT.npz OUT.npz"""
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
def sol(b, tr):
    return np.asarray(s.olu_solve([np.ascontiguousarray(b)] + Z7, tr)[0])
def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
t0 = time.time()
d, F, pmin, pmax = s.newton_s(list(z), 0)
d = np.asarray(d[0])
nF = float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())
eD = np.zeros(L); eD[-1] = 1.0
g = sol(eD, True)
r = sol(g / np.linalg.norm(g), False)
q = sol(r / np.linalg.norm(r), True)
print(f"D {mt['D_str']} kfreeze {mt['kfreeze']} freeze_m {mt['freeze_m']} two_pi {mt['two_pi']}: max |F| {nF:.3e}; "
      f"pivots {pmin:.3e} .. {pmax:.3e}; newton_s {time.time() - t0:.0f} s", flush=True)
print(f"  |g| {np.linalg.norm(g):.3e} (gain {np.abs(g).sum():.3e}), |r| {np.linalg.norm(r):.3e}, |q| "
      f"{np.linalg.norm(q):.3e}; sigma_min estimates |g|/|r| ... 1/sqrt(|r|): {1 / np.sqrt(np.linalg.norm(r)):.3e}, "
      f"|r|/|q| {np.linalg.norm(r) / np.linalg.norm(q):.3e}", flush=True)
print(f"  cos(d, r) {cos(d, r):+.8f}, cos(g, q) {cos(g, q):+.8f}; r_Delta/|r| {r[-1] / np.linalg.norm(r):+.6e}, "
      f"d_Delta/|d| {d[-1] / np.linalg.norm(d):+.6e}", flush=True)
o = 2 * M
for name, v, w in (("step d, g", d, g), ("inverse r, q", r, q)):
    dn, gn = v / np.abs(v).max(), w / np.abs(w).max()
    print(f"  {name}: right cos(node p, node m) {cos(dn[o:o + M], dn[o + M:o + 2 * M]):+.6f}, cos(p1, m_h) "
          f"{cos(dn[:M], dn[5 * M:6 * M]):+.6f}, |c0| {np.abs(dn[M:2 * M]).max():.2e}, |node c| "
          f"{np.abs(dn[4 * M:5 * M]).max():.2e}; left cos(centre p, centre m) {cos(gn[:M], gn[M:2 * M]):+.6f}, "
          f"cos(centre p, horizon p) {cos(gn[:M], gn[3 * M:4 * M]):+.6f}, |centre c| {np.abs(gn[2 * M:3 * M]).max():.2e}, "
          f"phase {gn[-1]:.2e}", flush=True)
rng = np.random.default_rng(1129)
for tr, name in ((False, "right J^-1 B"), (True, "left J^-T B")):
    X = np.array([sol(rng.standard_normal(L), tr) for _ in range(8)]).T
    nrm = np.linalg.norm(X, axis=0)
    sv = np.linalg.svd(X / nrm, compute_uv=False)
    print(f"  {name}: |x| {nrm.min():.3e} .. {nrm.max():.3e}; singular values of the normalized columns "
          + ", ".join(f"{v:.2e}" for v in sv), flush=True)
np.savez(sys.argv[2], d=d, g=g, inv_d=r, inv_g=q)
