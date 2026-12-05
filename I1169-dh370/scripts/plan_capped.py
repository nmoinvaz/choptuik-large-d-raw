"""Per M: the plan's steps (old powf planner, venv's hpkernel), how many are below hmax (those are the steps whose h the root sets)."""
import sys, os, time
import numpy as np
sys.path.insert(0, sys.argv[1])
import highm_check as H
_rz = H.resample_z
H.resample_z = lambda *a, method=None, **k: _rz(*a, **k)
for M in [int(v) for v in sys.argv[2].split(",")]:
    t0 = time.time()
    s, zh, zl, m = H.solver_at(M, 1)
    segs = s.get_segs()
    h = np.concatenate([np.diff(np.asarray(g)) for g in segs])
    pts = sum(len(g) for g in segs)
    free = int((np.abs(h) < 0.05 * (1 - 1e-9)).sum())
    print(f"M {M}: {len(segs)} segs, {pts} points, {len(h)} steps, {free} steps below hmax 0.05 ({100*free/len(h):.0f}%), min h {np.abs(h).min():.3e}, {time.time()-t0:.0f} s", flush=True)
