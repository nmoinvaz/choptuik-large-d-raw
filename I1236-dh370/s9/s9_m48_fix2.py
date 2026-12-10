import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
os.environ.setdefault("DSS_SOLVER_DIR", "/home/nathan/Source/choptuik-1236/solver")
import numpy as np
from hpkernel.driver import make_solver, newton_solve, resample_z
import complexd_check as cc
M = 48
d = np.load("/home/nathan/Source/i1236-dh370-work/s7/complexd_state_D4_M32.npz")
zh, zl = resample_z(d["zh"] + d["zl"], 32, M, len(cc.NL))
s0 = make_solver(4.0, 32, nodes=cc.NL, kt=36, kc=60, ks=100)
s = make_solver(4.0, M, nodes=cc.NL, kt=36, kc=60, ks=100)
s.set_segs(s.plan(zh, zl, 1e-32, 0.05))
zh, zl, hist = newton_solve(s, zh, zl, tol=1e-29, it_max=14, verbose=True)
print(["%.2e" % h["F"] for h in hist])
if hist[-1]["F"] < 1e-28:
    np.savez(f"/home/nathan/Source/i1236-dh370-work/s9m48/complexd_state_D4_M{M}.npz", zh=zh, zl=zl)
    print("saved")
