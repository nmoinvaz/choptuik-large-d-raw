import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import s9_check as sc
s, zh, zl, M = sc.stored("/home/nathan/Source/choptuik-1236/hp/data/lowD_states/lowDhm_D3.5000_M96.npz", 4)
ch, cl = cd.lift(s, zh, zl)
for eta in (0.0, 0.0625):
    t = time.time()
    fh, fl = s.residual_c(ch, cl, eta, 0.0)[:2]
    fh = np.asarray(fh)
    print("eta", eta, "residual finite", bool(np.isfinite(fh).all()), "max", float(np.abs(fh).max()), f"{time.time()-t:.0f}s", flush=True)
nb = len(s.stair_map_c(0.0625, 0.0))
print("blocks", nb, flush=True)
for b in (0, 1):
    t = time.time()
    h, l = s.block_dd_c(ch, cl, b, 0.0625, 0.0)
    h = np.asarray(h)
    bad = np.nonzero(~np.isfinite(h))[0]
    print("block", b, "nonfinite", len(bad), bad[:5], f"{time.time()-t:.0f}s", flush=True)
