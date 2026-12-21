"""the pinned first correction at z*, at z* rounded to double-double, and at z* with Delta one ulp up"""
import sys, time
sys.path.insert(0, "/Users/nathan/Source/octo-1239/hp")
import numpy as np
from hpkernel import driver as drv
from octo_corrector import PinnedO, o8_of_q, omax
import newton_od_check as chk
zq, meta = drv.load_q(chk.STATE)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=36, kc=146, ks=130, threads=3, kfreeze=13)
s.set_segs(s.plan(zq[0], zq[1], 1e-32, 0.05))
zs = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in o8_of_q(zq)]
c8 = [np.ascontiguousarray(np.asarray(p, dtype=float)) for p in s.residual_o(zs)]
so = PinnedO(s, c8[0], c8[1], c8=c8)
za = [p.copy() for p in zs]
zb = [zs[0].copy(), zs[1].copy()] + [np.zeros_like(zs[0]) for _ in range(6)]
zc = [p.copy() for p in zs]; zc[0][-1] = np.nextafter(zc[0][-1], np.inf)
for name, z in (("z*", za), ("dd", zb), ("ulp", zc)):
    t0 = time.time()
    d, Fh, Fl, pmin, pmax = so.newton_o(z)
    dd = np.asarray(d[0]) + np.asarray(d[1])
    i = int(np.argmax(np.abs(dd)))
    print(f"{name}: max|F-c| {omax((Fh, Fl)):.3e}, max|dz| {np.abs(dd).max():.3e} at {i} of {len(dd)}, dDelta {dd[-1]:+.3e}, "
          f"max|z - z*| {chk.max_err(z, zs):.2e}, piv {pmin:.1e}..{pmax:.1e} ({time.time() - t0:.0f} s)", flush=True)
