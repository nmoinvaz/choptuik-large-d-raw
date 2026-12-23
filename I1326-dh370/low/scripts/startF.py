import sys, math, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326m/hp"))
import numpy as np, mpmath as mp
from octo_corrector import load_o
from form_s import make_solver_s
for path in sys.argv[1:]:
    z8, meta = load_o(path)
    with mp.workdps(60):
        D = mp.mpf(meta["D_str"])
    ks = max(meta["ks"], 500, math.ceil(2 * (float(D) - 2)) + 20)
    s = make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=meta.get("kt", 36), kc=meta["kc"], ks=ks, threads=1,
                      segs=meta["segs"], mob=meta.get("hmob", 0.0), kfreeze=13)
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(8)])
    print(os.path.basename(os.path.dirname(path)) + "/" + os.path.basename(path), "D", float(D), "ks", ks,
          "max|F| %.3e" % np.abs(np.asarray(F[0]) + np.asarray(F[1])).max(), flush=True)
