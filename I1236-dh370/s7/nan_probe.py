import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
import complexd_check as cc
import complexd as cd
s, zh, zl = cc.fixture(32, os.path.expanduser("~/Source/i1236-dh370-work/s7"))
ch, cl = cd.lift(s, zh, zl)
for eta in [0.0, 1e-6, 0.01, 0.0625]:
    fh, fl = s.residual_c(ch, cl, eta, 0.0)
    fh = np.asarray(fh)
    bad = np.flatnonzero(~np.isfinite(fh))
    print(f"eta {eta}: |F| max {np.nanmax(np.abs(fh)):.3e}, non-finite rows {len(bad)} first {bad[:8].tolist()}", flush=True)
