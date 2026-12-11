"""Order (k6): residual at M 512 with every segment on the plan the kernel asks for (tol 1e-30, hmax 0.05), against the stored plan.
python k6_replan_all.py STATE.npz [--mutate]   --mutate puts NaN into one node-block entry of z: the finite check must then fire (exit 1)."""
import os, sys
sys.path.insert(0, os.path.join(os.environ["HP_REPO"], "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
zh, zl, meta, segs_t, iv = pilot.start_state(*load(sys.argv[1]))
ch = pilot.Chart(zh, zl, meta, 14, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
M = int(meta["M"]); s = ch.s
def res(tag):
    r = s.residual(zh, zl); F = np.asarray(r[0]) + np.asarray(r[1]); bad = int((~np.isfinite(F)).sum())
    print(f"{tag}: |F|_2 (finite part) {np.linalg.norm(F[np.isfinite(F)]):.3e}, non-finite {bad}", flush=True); return bad
b0 = res("stored plan")
plan = s.plan(zh, zl, 1e-30, 0.05)
s.set_segs([list(g) for g in plan])
if "--mutate" in sys.argv:
    zh = zh.copy(); zh[2 * M + 3 * M + 7] = np.nan
b1 = res("asked plan, every segment")
print("steps", sum(len(g) - 1 for g in plan)); sys.exit(1 if b1 else 0)
