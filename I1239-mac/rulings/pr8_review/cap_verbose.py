"""t5: the junk case's rust run at it_max 1, verbose, to see the ladder's own stop and the capped judgment"""
import sys, numpy as np
sys.path.insert(0, ".")
import newton_od_check as C
from hpkernel import driver as drv
from octo_corrector import PinnedO, newton_od
zq, meta = drv.load_q(C.STATE)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta.get("kt", 36), kc=meta.get("kc", 146),
                    ks=meta.get("ks", 130), threads=4, kfreeze=13)
s.set_segs(s.plan(zq[0], zq[1], 1e-32, 0.05))
zs = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in C.o8_of_q(zq)]
c8 = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in s.residual_o(zs)]
z0 = [zs[0].copy(), zs[1].copy()] + [np.zeros_like(zs[0]) for _ in range(6)]
z0[1][0] += 1e-20 * z0[0][0]
z, hist, conv = newton_od(PinnedO(s, c8[0], c8[1], c8=[p.copy() for p in c8]), z0, tol=1e-60, it_max=1, verbose=True,
                          engine="rust", junk_w=8, delta_max=1e-2, tol_dz=1e-30)
print("converged", conv, "last record", {k: hist[-1].get(k) for k in ("mode", "junk_floor", "dz", "engine")})
