"""graft.py HP START.npz GRID.npz OUT.npz THREADS: START's fields on GRID's layout (its nodes, ks, kc, kt, segs, hmob); #1326.
The two may differ in the last node only. Its p, m, c are then the solver's own integration from the node before it: the
last segment's rows of the residual with zeros there. The rows must vanish when the values are put in (bar 1e-30)."""
import sys
sys.path.insert(0, sys.argv[1])
import mpmath as mp
import numpy as np
from form_s import blocks_s, make_solver_s
from octo_corrector import delta_digits, load_o, o8, save_o
z, m = load_o(sys.argv[2])
_, g = load_o(sys.argv[3])
M, K = int(m["M"]), len(m["nodes"])
if list(m["nodes"])[:-1] != list(g["nodes"])[:-1] or len(g["nodes"]) != K or int(g["M"]) != M or float(m["D"]) != float(g["D"]):
    raise SystemExit("different layout or D")
mp.mp.dps = 60
s = make_solver_s(mp.mpf(m["D_str"]), M, list(g["nodes"]), kt=int(g.get("kt", 36)), kc=int(g["kc"]), ks=int(g["ks"]),
                  threads=int(sys.argv[5]), kfreeze=13, segs=g["segs"], mob=float(g["hmob"]))
node = slice(2 * M + 3 * M * (K - 1), 2 * M + 3 * M * K)
rows = slice(3 * M * (K - 1), 3 * M * K)


def residual(parts):
    return s.residual_s([np.ascontiguousarray(p) for p in parts])


def show(name, F):
    print(f"{name}: max |F| per block " + " ".join(f"{x:.1e}" for x in blocks_s(F, M, K)), flush=True)


if list(m["nodes"]) != list(g["nodes"]):
    z0 = [np.array(p, dtype=float) for p in z]
    show("the start's values left at the moved node", residual(z0))
    for p in z0:
        p[node] = 0.0
    F0 = residual(z0)
    old = np.asarray(z[0])[node]
    sign = 1.0 if np.dot(np.asarray(F0[0])[rows], old) > 0 else -1.0
    zn = [np.array(p, dtype=float) for p in z]
    for q in range(8):
        zn[q][node] = sign * np.asarray(F0[q])[rows]
    z = o8([np.ascontiguousarray(p) for p in zn])
    F = residual(z)
    show(f"moved to {g['nodes'][-1]:.6f}", F)
    left = float(np.abs(np.asarray(F[0])[rows]).max())
    print(f"last segment's rows after the move {left:.1e}, largest change of a value {np.abs(np.asarray(z[0])[node] - old).max():.1e}", flush=True)
    if left > 1e-30:
        raise SystemExit("the moved node does not solve its segment")
m.update({k: g[k] for k in ("ks", "kc", "kt", "segs", "hmob", "plan_tol", "nodes") if k in g})
save_o(sys.argv[4], z, m)
print(f"start: Delta {delta_digits(z, 20)}, ks {m['ks']} kc {m['kc']} a {m['hmob']} steps {sum(len(t) - 1 for t in m['segs'])}")
