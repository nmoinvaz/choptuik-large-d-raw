"""state_res.py HP STATE.npz ...: the full system's (kfreeze 13) max octo-double residual and Delta of each state."""
import sys
sys.path.insert(0, sys.argv[1])
import mpmath as mp
import numpy as np
from form_s import make_solver_s
from octo_corrector import delta_digits, load_o
mp.mp.dps = 60
for path in sys.argv[2:]:
    z, m = load_o(path)
    s = make_solver_s(mp.mpf(m["D_str"]), int(m["M"]), list(m["nodes"]), kt=int(m.get("kt", 36)), kc=int(m["kc"]),
                      ks=int(m["ks"]), threads=1, kfreeze=13, segs=m["segs"], mob=float(m["hmob"]))
    F = s.residual_s([np.ascontiguousarray(np.asarray(p)) for p in z])
    print(f"{path.split('third/')[-1]}: full max|F| {float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max()):.3e}, "
          f"Delta {delta_digits(z, 40)}", flush=True)
