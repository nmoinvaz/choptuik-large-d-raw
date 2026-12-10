import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1236/hp"))
import numpy as np
from multidouble import dd_add, dd_norm
import complexd_check as cc
import complexd as cd
s, zh, zl = cc.fixture(32, os.path.expanduser("~/Source/i1236-dh370-work/s7"))
zh, zl = cd.lift(s, zh, zl)
eta = float(sys.argv[1])
for it in range(4):
    t0 = time.time()
    try:
        dh, dl, fh, fl = s.newton_c(zh, zl, eta, 0.0, 0)
    except Exception as e:
        print(f"step {it}: {e} ({time.time()-t0:.0f} s); |z| finite {np.isfinite(zh).all()}", flush=True)
        np.save(f"nan_state_eta{eta}.npy", zh)
        break
    dh = np.asarray(dh)
    print(f"step {it}: |F| {float(dd_norm(fh, fl)):.3e}, |dz|/|z| {float(dd_norm(dh, dl)/dd_norm(zh, zl)):.3e}, max|dz| {np.abs(dh).max():.3e} at {int(np.abs(dh).argmax())}, finite {np.isfinite(dh).all()} ({time.time()-t0:.0f} s)", flush=True)
    zh, zl = dd_add(zh, zl, dh, dl)
