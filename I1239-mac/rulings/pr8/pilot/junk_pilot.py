"""pilot of newton_od_check's junk case: both engines at tol_dz 1e-45, verbose, to measure each one's floor of the
projected correction before the check's tol_dz is fixed"""
import sys, time
sys.path.insert(0, "/Users/nathan/Source/octo-1239/hp")
import numpy as np
from hpkernel import driver as drv
from octo_corrector import PinnedO, newton_od, o8_of_q, junk_subspace_o
import newton_od_check as chk

zq, meta = drv.load_q(chk.STATE)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=36, kc=146, ks=130, threads=3, kfreeze=13)
s.set_segs(s.plan(zq[0], zq[1], 1e-32, 0.05))
zs = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in o8_of_q(zq)]
c8 = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in s.residual_o(zs)]
z0 = [zs[0].copy(), zs[1].copy()] + [np.zeros_like(zs[0]) for _ in range(6)]
d0 = PinnedO(s, c8[0], c8[1], c8=[p.copy() for p in c8]).newton_o(z0)[0]
V, sk, sd = junk_subspace_o(s, 8, 1e-2)
J0 = float(np.abs(V @ (V.T @ (np.asarray(d0[0]) + np.asarray(d0[1])))).max()) if V.shape[1] else 0.0
print(f"L {len(zs[0])}, Delta {zs[0][-1]}, V {V.shape[1]} sigma kept {sk}, other {sd}, J0 {J0:.3e}, |dz0| {np.abs(d0[0]).max():.3e}", flush=True)
print("Delta components of V:", V[-1, :] if V.shape[1] else None, flush=True)
for engine in ("rust", "py"):
    so = PinnedO(s, c8[0], c8[1], c8=c8)
    t0 = time.time()
    z, hist, conv = newton_od(so, [p.copy() for p in z0], tol=1e-60, it_max=12, verbose=True, engine=engine,
                              junk_w=8, delta_max=1e-2, tol_dz=1e-45)
    print(f"{engine}: converged {conv}, {len(hist)} records, Delta - Delta* {chk.delta_diff(z, zs):+.3e}, "
          f"move along V {chk.along(V, z, z0):.3e}, {time.time() - t0:.0f} s", flush=True)
    for r in hist:
        print("   ", {k: r[k] for k in ("it", "F", "F_new", "dz", "dz_new", "lam", "mode", "junk_floor", "engine") if k in r}, flush=True)
