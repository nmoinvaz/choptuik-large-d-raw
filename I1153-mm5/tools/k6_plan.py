"""Order (k6): steps per segment of the stored plan against the plan the kernel asks for (Solver.plan, tol 1e-30, hmax 0.05) at the state, every segment.
python k6_plan.py STATE.npz [STATE.npz ...]   (same chart set-up as weak_dir.py; the stored plan is the state's meta segs)"""
import os, sys, json
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
for st in sys.argv[1:]:
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(st))
    ch = pilot.Chart(zh, zl, meta, 14, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
    stored = [len(g) - 1 for g in meta["segs"]]
    plan = ch.s.plan(zh, zl, 1e-30, 0.05)
    asked = [len(g) - 1 for g in plan]
    print(os.path.basename(st), "M", meta["M"], "valley segment", ch.b, flush=True)
    print("  stored steps", stored, "sum", sum(stored)); print("  asked  steps", asked, "sum", sum(asked))
    print("  stored/asked < 1 in segments", [i for i, (a, b) in enumerate(zip(stored, asked)) if a < b], flush=True)
