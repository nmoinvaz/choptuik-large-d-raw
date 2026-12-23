"""Real solves at M 32 (the complex-D fixture's setup) at D 4 and D 5: Delta against the stored double-double values."""
import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd_check as cc
from hpkernel.driver import make_solver, newton_solve, seed_from_f64
import mpmath as mp
mp.mp.dps = 40
M = int(sys.argv[1]) if len(sys.argv) > 1 else 32
STORED = {4: "3.445452402227821349971511914892320", 5: "3.2217019446266639214276274640503210"}
for Dr in (4, 5):
    D, zh, zl = seed_from_f64(f"/home/nathan/Source/choptuik-1236/solver/data/neB_kc39_D{Dr}.0000.npy", M, kc=39, nodes=cc.NL)
    s = make_solver(D, M, nodes=cc.NL, kt=36, kc=60, ks=100)
    s.set_segs(s.plan(zh, zl, 1e-32, 0.05))
    zh, zl, hist = newton_solve(s, zh, zl, tol=1e-29, it_max=int(os.environ.get("ITMAX", 12)), verbose=False)
    d = mp.mpf(float(zh[-1])) + mp.mpf(float(zl[-1]))
    print(f"D {Dr} M {M}: {len(hist)} steps, |F| {hist[-1]['F']:.2e}, Delta {mp.nstr(d, 20)}, stored {STORED[Dr][:22]}, "
          f"M-truncation {mp.nstr(d - mp.mpf(STORED[Dr]), 4)}", flush=True)
    np.savez(f"/home/nathan/Source/out-1236/ofa/real_D{Dr}_M{M}.npz", zh=zh, zl=zl)
