"""Order (k8): step counts per segment of the plans Solver.plan gives at a state for several (tol, hmax); plan only, no residual or jvp.
    python k8_plans.py STATE.npz OUT.json [--threads N]"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
A = sys.argv
thr = int(A[A.index("--threads") + 1]) if "--threads" in A else 14
zh, zl, meta, segs_t, iv = pilot.start_state(*load(A[1]))
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
ch.replan(zh, zl, 1e-30, 0.05)
s = ch.s; out = {"stored": [len(g) - 1 for g in ch.segs]}
for name, tol, hmax in (("asked", 1e-30, 0.05), ("fine", 1e-31, 0.005), ("tol_only", 1e-31, 0.05), ("hmax_only", 1e-30, 0.005)):
    t = time.time(); out[name] = [len(g) - 1 for g in s.plan(zh, zl, tol, hmax)]
    print(name, tol, hmax, sum(out[name]), out[name], f"{time.time() - t:.0f} s", flush=True)
print("stored", sum(out["stored"]), out["stored"])
json.dump(out, open(A[2], "w"))
