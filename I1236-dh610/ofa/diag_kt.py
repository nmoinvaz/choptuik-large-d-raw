"""finiteness and size of the lifted residual at Im D of the saved y = 0.125 state, by interval Taylor terms kt (M 32, D 4)"""
import sys, os, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
from hpkernel.driver import make_solver
import complexd as cd
import complexd_delta as cdl
d = np.load("real_D4_M32.npz")
st = np.load("cstate_D4_M32_y0.125.npz")
for kt in (36, 42, 48, 60):
    s = make_solver(4.0, 32, nodes=cdl.NL, kt=kt, kc=60, ks=100)
    s.set_segs(s.plan(d["zh"], d["zl"], 1e-32, 0.05))
    row = []
    for e in (0.125, 0.15625, 0.1875, 0.25, 0.5):
        t0 = time.time()
        fh, fl = s.residual_c(st["ch"], st["cl"], e, 0.0)
        f = np.abs(np.asarray(fh) + np.asarray(fl))
        row.append(f"y {e}: max {np.nanmax(f) if np.isfinite(f).any() else float('nan'):.2e} nonfinite {int((~np.isfinite(f)).sum())} ({time.time()-t0:.1f} s)")
    print(f"kt {kt}: " + "; ".join(row), flush=True)
