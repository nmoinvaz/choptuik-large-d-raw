import sys, os, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
os.environ.setdefault("DSS_SOLVER_DIR", "/home/nathan/Source/choptuik-1236/solver")
import numpy as np
from hpkernel.driver import make_solver, newton_solve, seed_from_f64
import complexd_check as cc
M = 48
D, zh, zl = seed_from_f64(os.path.join(cc.HERE, "..", "solver", "data", "neB_kc39_D4.0000.npy"), M, kc=39, nodes=cc.NL)
s = make_solver(D, M, nodes=cc.NL, kt=36, kc=60, ks=100)
s.set_segs(s.plan(zh, zl, 1e-32, 0.05))
out = "/home/nathan/Source/i1236-dh370-work/s9m48"
t0 = time.time()
for chunk in range(6):
    zh, zl, hist = newton_solve(s, zh, zl, tol=1e-29, it_max=10, verbose=False)
    print(chunk, f"{time.time() - t0:.0f} s", ["%.1e" % h["F"] for h in hist], flush=True)
    np.savez(f"{out}/partial_M48.npz", zh=zh, zl=zl)
    if hist[-1]["F"] < 1e-28:
        np.savez(f"{out}/complexd_state_D4_M{M}.npz", zh=zh, zl=zl)
        print("saved", flush=True)
        break
