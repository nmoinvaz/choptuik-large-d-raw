"""newton_qd's sel (w 4, junk) from the stored converged D 4 state, not moved, both engines, with per-step lines.
Run from hp/: python3 run_with_driver.py DRIVER sel_from_stored.py"""
import time
import numpy as np
from hpkernel import driver as drv

z0, meta = drv.load_q("data/lowD_states/lowD_D4.0000_M48.npz")
out = {}
for eng in ("py", "rust"):
    z = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in z0]
    s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta.get("kt", 36), kc=meta.get("kc", 146),
                        ks=meta.get("ks", 130), threads=3, kfreeze=meta.get("kfreeze"))
    s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
    t0 = time.time()
    print(f"== {eng}", flush=True)
    zq, hist, conv = drv.newton_qd(s, z, tol=1e-50, it_max=6, verbose=True, engine=eng, w=4, junk=True)
    for r in hist:
        print("   ", {k: r.get(k) for k in ("it", "F", "dz", "lam", "F_new", "dz_new", "mode", "junk_floor", "engine")}, flush=True)
    print(f"{eng}: converged {conv}, Delta {zq[0][-1]!r} {zq[1][-1]!r} {zq[2][-1]!r} [{time.time()-t0:.0f} s]", flush=True)
    out[eng] = zq
dD = (out["rust"][0][-1] - out["py"][0][-1]) + (out["rust"][1][-1] - out["py"][1][-1]) + (out["rust"][2][-1] - out["py"][2][-1])
print(f"Delta_rust - Delta_py {dD:+.2e}")
