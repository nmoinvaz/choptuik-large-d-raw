"""py's sel floor: the Newton correction at the stored converged D 4 state, projected off junk_subspace_q's directions
the way newton_qd's Python loop does (V (V^T d) in f64, subtracted in quad-double) and exactly (80 digits).
Run from hp/: python3 run_with_driver.py DRIVER leak_diag.py [--mutate]  (--mutate: skip the projection, must show
the junk correction itself as the projected max)."""
import sys, time
import numpy as np
import mpmath as mp
from hpkernel import driver as drv

mut = "--mutate" in sys.argv
z, meta = drv.load_q("data/lowD_states/lowD_D4.0000_M48.npz")
z = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in z]
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta.get("kt", 36), kc=meta.get("kc", 146),
                    ks=meta.get("ks", 130), threads=4, kfreeze=meta.get("kfreeze"))
s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
t0 = time.time()
st = s.newton_q(*z)
print(f"newton_q: max|F| {drv.qmax(st[4:6]):.2e}, max|d| {np.abs(st[0]).max():.2e} [{time.time()-t0:.0f} s]", flush=True)
V, sk, sd = drv.junk_subspace_q(s, 4, 1e-2)
print(f"junk_subspace_q: {V.shape[1]} junk directions (sigma {sk}), {len(sd)} weak with Delta content [{time.time()-t0:.0f} s]",
      flush=True)
d = [np.asarray(p) for p in st[:4]]
L = len(d[0]); zero = np.zeros(L)
# the Python loop's projection
c64 = V @ (V.T @ (d[0] + d[1] + d[2] + d[3]))
pd = drv.qd_axpy(-1.0, np.ascontiguousarray(c64 if not mut else 0 * c64), zero, zero, zero, *d)
nd_py = float(np.abs(pd[0]).max())
# exact: 80 digits
mp.mp.dps = 80
dx = [mp.mpf(float(d[0][i])) + mp.mpf(float(d[1][i])) + mp.mpf(float(d[2][i])) + mp.mpf(float(d[3][i])) for i in range(L)]
Vm = [[mp.mpf(float(V[i, j])) for j in range(V.shape[1])] for i in range(L)]
coef = [mp.fsum(Vm[i][j] * dx[i] for i in range(L)) for j in range(V.shape[1])]
cx = [mp.fsum(Vm[i][j] * coef[j] for j in range(V.shape[1])) for i in range(L)]
px = [dx[i] - (0 if mut else cx[i]) for i in range(L)]
nd_x = max(abs(v) for v in px)
junk = max(abs(v) for v in cx)
pyx = [mp.mpf(float(pd[0][i])) + mp.mpf(float(pd[1][i])) + mp.mpf(float(pd[2][i])) + mp.mpf(float(pd[3][i])) for i in range(L)]
leak_py = max(abs(mp.fsum(Vm[i][j] * pyx[i] for i in range(L))) for j in range(V.shape[1]))
leak_x = max(abs(mp.fsum(Vm[i][j] * px[i] for i in range(L))) for j in range(V.shape[1]))
print(f"|V V^T d|_max (junk correction) {mp.nstr(junk, 3)}")
print(f"projected max: py's f64 projection {nd_py:.2e}, exact {mp.nstr(nd_x, 3)}")
print(f"leak |V^T proj(d)|_max: py {mp.nstr(leak_py, 3)}, exact {mp.nstr(leak_x, 3)}")
print(f"py floor / junk correction {float(nd_py / junk):.2e}  (mutate {mut})")
