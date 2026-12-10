"""newton_solve on a PinnedSolver: engine "py" against "auto" (which takes Solver.newton_loop where hasattr finds it).
A pinned offset c on the horizon block's p rows changes the equations to F(z) - c = 0. The test: from the stored
state (a root of F), both engines solve F(z) = c; the pinned residual max |F(z) - c| of each result tells which
problem each solved. Run from hp/ of the worktree whose driver is installed."""
import sys
import numpy as np
from hpkernel import driver as drv
from pinning import PinnedSolver

path = sys.argv[1] if len(sys.argv) > 1 else "data/lowD_states/lowD_D4.0000_M48.npz"
zh, zl, meta = drv.load(path)
s = drv.make_solver(meta["D"], meta["M"], nodes=list(meta["nodes"]), kt=meta["kt"], kc=meta["kc"], ks=meta["ks"],
                    segs=meta.get("segs"), threads=4, kfreeze=meta.get("kfreeze"))
if not meta.get("segs"):
    s.set_segs(s.plan(zh, zl, 1e-32, 0.05))
M = meta["M"]
h = np.full(M, 1e-12)
ps = PinnedSolver(s, M, h, np.zeros(M))
print("hasattr(PinnedSolver, 'newton_loop'):", hasattr(ps, "newton_loop"))
out = {}
for eng in ("py", "auto"):
    a, b, hist = drv.newton_solve(ps, zh.copy(), zl.copy(), tol=1e-27, it_max=8, verbose=False, engine=eng)
    Fh, Fl = ps.residual(np.asarray(a), np.asarray(b))
    Gh, Gl = s.residual(np.asarray(a), np.asarray(b))
    out[eng] = (np.asarray(a), np.asarray(b))
    print(f"engine {eng}: {len(hist)} records, pinned max|F - c| {float(np.abs(np.asarray(Fh) + np.asarray(Fl)).max()):.2e}, "
          f"bare max|F| {float(np.abs(np.asarray(Gh) + np.asarray(Gl)).max()):.2e}, Delta {float(a[-1]):.17f}")
d = float(np.abs((out["py"][0] - out["auto"][0]) + (out["py"][1] - out["auto"][1])).max())
print(f"max |z_py - z_auto| {d:.2e}")
