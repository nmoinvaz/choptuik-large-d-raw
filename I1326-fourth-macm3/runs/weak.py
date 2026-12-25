"""weak.py STATE.npz...: the smallest singular values of form S's octo-double Jacobian at the state's own settings, each
with its Delta component and p1's largest harmonics in the right singular vector."""
import sys
import numpy as np
import form_s as fs
from harm import harm
from octo_corrector import load_o
from mpmath import mp

for path in sys.argv[1:]:
    z, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"])
    K = len(nodes)
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    s = fs.make_solver_s(D, M, nodes, segs=meta["segs"], mob=float(meta.get("hmob", 0) or 0), kt=int(meta["kt"]),
                         kc=int(meta["kc"]), ks=int(meta["ks"]), threads=5, kfreeze=int(meta["kfreeze"]))
    d, F, pmin, pmax = s.newton_s(list(z))
    L = s.size_s
    zero = np.zeros(L)

    def solve(v, tr):
        return np.asarray(s.olu_solve([np.ascontiguousarray(v)] + [zero] * 7, tr)[0])
    e = np.zeros(L)
    e[-1] = 1.0
    print(f"{path}: M {M} kf {meta['kfreeze']}: max|F| {np.abs(np.asarray(F[0]) + np.asarray(F[1])).max():.1e}, pivots "
          f"{pmin:.1e}..{pmax:.1e}, Delta's gain {np.abs(solve(e, True)).sum():.1e}", flush=True)
    for sig, x in fs.weakest(solve, L, 6, 8, 0):
        h = harm(x[:M], True)
        top = sorted(h, key=lambda k: -h[k])[:3]
        print(f"  sigma {sig:.2e}  Delta comp {abs(x[-1]):.1e}  |p1 part| {np.linalg.norm(x[:M]):.1e}  p1 harmonics "
              + " ".join(f"{k}:{h[k]:.1e}" for k in top), flush=True)
