"""Order (k6) diagnosis: is the residual at the state finite, per section? (the f64 LU of weak_dir failed with a NaN pivot at column 1026 at M 512)
python k6_resid.py STATE.npz   same chart set-up as weak_dir.py; no Jacobian, no LU."""
import os, sys, time
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
t0 = time.time(); log = lambda m: print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)
zh, zl, meta, segs_t, iv = pilot.start_state(*load(sys.argv[1]))
M, K = int(meta["M"]), len(meta["nodes"])
ch = pilot.Chart(zh, zl, meta, 14, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, log)
ch.replan(zh, zl, 1e-30, 0.05); s = ch.s; n = len(zh)
log(f"M {M} n {n} replan done {time.time()-t0:.0f} s; finite z {np.isfinite(zh).all()}")
r = s.residual(zh, zl)
F = np.asarray(r[0]) + np.asarray(r[1])
fin = np.isfinite(F)
log(f"|F|_2 {np.linalg.norm(F[fin]):.3e}, non-finite entries {int((~fin).sum())} of {n}, first {np.flatnonzero(~fin)[:10].tolist()}")
for name, lo, hi in (("centre", 0, 2 * M), ("nodes", 2 * M, (2 + 4 * K - 0) * M if False else 2 * M + 4 * K * M), ("horizon", 2 * M + 4 * K * M, n - 1), ("Delta", n - 1, n)):
    seg = F[lo:hi]; log(f"  {name:8s} entries {hi-lo:6d} non-finite {int((~np.isfinite(seg)).sum())} max|F| finite {np.abs(seg[np.isfinite(seg)]).max() if np.isfinite(seg).any() else float('nan'):.3e}")
bad = np.flatnonzero(~fin); nb = bad[bad >= 2 * M]
blk = np.unique((nb - 2 * M) // M)
log("non-finite M-blocks (node, comp): " + " ".join(f"({b // 4},{b % 4})" for b in blk))
for b in blk[:4]:
    seg = F[2 * M + b * M: 2 * M + (b + 1) * M]; log(f"  block {b}: non-finite {int((~np.isfinite(seg)).sum())} of {M}, first at {int(np.flatnonzero(~np.isfinite(seg))[0])}")
log(f"node k values (meta nodes): {meta['nodes']}")
