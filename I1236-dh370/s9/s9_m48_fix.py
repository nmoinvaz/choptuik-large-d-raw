import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
os.environ.setdefault("DSS_SOLVER_DIR", "/home/nathan/Source/choptuik-1236/solver")
import numpy as np
from hpkernel.driver import make_solver, newton_solve, seed_from_f64
import complexd_check as cc
M = int(sys.argv[1])
D, zh, zl = seed_from_f64(os.path.join(cc.HERE, "..", "solver", "data", "neB_kc39_D4.0000.npy"), M, kc=39, nodes=cc.NL)
s = make_solver(D, M, nodes=cc.NL, kt=36, kc=60, ks=100)
s.set_segs(s.plan(zh, zl, 1e-32, 0.05))
zh, zl, hist = newton_solve(s, zh, zl, tol=1e-29, it_max=int(sys.argv[2]), verbose=True)
print([ "%.2e" % h["F"] for h in hist])
