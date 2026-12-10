import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
import complexd_check as cc
import complexd as cd
s, zh, zl = cc.fixture(32, os.path.expanduser("~/Source/i1236-dh370-work/s7"))
ch, cl = cd.lift(s, zh, zl)
n = len(ch)
for eta in [0.01, 0.0625]:
    t0 = time.time()
    out = s.jacobian_c(ch, cl, eta, 0.0)
    jh = np.asarray(out[0]) if isinstance(out, (tuple, list)) else np.asarray(out)
    print(f"eta {eta}: jacobian_c {time.time()-t0:.0f} s, shape {jh.shape}, type {type(out)}", flush=True)
    jh = jh.reshape(-1) if jh.ndim == 1 else jh
    ld = jh.size // n if jh.ndim == 1 else None
    J = jh.reshape(n, ld) if ld else jh
    bad = ~np.isfinite(J)
    cols = np.flatnonzero(bad.any(axis=1)) if ld else np.flatnonzero(bad.any(axis=0))
    print(f"  non-finite entries {int(bad.sum())}, columns {cols[:10].tolist()}", flush=True)
