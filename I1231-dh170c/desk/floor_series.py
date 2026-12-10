"""Series tails, sensitivities and the per-block residual at a lift checkpoint (#1231, floor_series.md).
cd hp && python3 <this> CKPT.npz   (hp of the checkout that made the checkpoint; the exact residual in double-double)"""
import sys, numpy as np
sys.path.insert(0, "."); import lowD_dd
from hpkernel import driver as d
zh, zl, m = d.load(sys.argv[1])
M = m["M"]; nodes = list(m["nodes"])
s = d.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m.get("segs"), threads=6)
if not m.get("segs"): print("meta has no segs: the plan is re-made by the solver")
Fh, Fl = s.residual(zh, zl)
F = np.abs(np.asarray(Fh) + np.asarray(Fl))
nb = (len(F) - 1) // (4 * M)
print("nodes", nodes, "kc", m["kc"], "ks", m["ks"], "L", len(F), "blocks", nb, "max |F| %.3e at index %d (block %d, row in block %d)" % (
    F.max(), F.argmax(), F.argmax() // (4 * M), F.argmax() % (4 * M)))
for b in range(nb):
    blk = F[b * 4 * M:(b + 1) * 4 * M]
    print(b, "%.2e" % blk.max(), "  argmax row", blk.argmax(), " (component %d of 4, harmonic %d)" % (blk.argmax() // M, blk.argmax() % M))
print("last row %.2e" % F[-1])
tc, th = lowD_dd.tails(s, zh, zl, nodes, M)
print("tail_c %.3e tail_h %.3e" % (tc, th))
if "--sens" in sys.argv:
    s.newton_mixed(zh, zl)     # the f64-Jacobian LU at this state, as the lift's records have
    sens = lowD_dd.sensitivity(s, M)
    print("sens_max %.3e" % max(sens), [float("%.3g" % v) for v in sens])
