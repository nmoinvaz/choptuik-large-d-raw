"""Does a one-ulp change of an input entry change the plan? M 32 of the stored jets input (anm-mac), plan recomputed here.
Entry 2M+3 is a field value at the first node (read by plan_path); entry 0 is centre data (not read: the control).
    python plan_sens.py <hp dir> <raw dir>
"""
import json, sys
import numpy as np
hp, raw = sys.argv[1:3]
sys.path.insert(0, hp)
import highm_check as H
ref = json.load(open(f"{raw}/anm-mac/jets_inputs/jets_inputs.json"))
inp = np.load(f"{raw}/anm-mac/jets_inputs/jets_inputs_inputs.npz")
M = 32
plan = ref["plans"][str(M)]
s, _, _, m = H.solver_at(M, 1, segs=plan)
zh0, zl0 = np.ascontiguousarray(inp[f"zh_{M}"]), np.ascontiguousarray(inp[f"zl_{M}"])
sha = lambda p: H.sha(np.concatenate([np.asarray(g) for g in p]))
base = s.plan(zh0, zl0, 1e-30, 0.05)
print("stored plan", sha(plan)[:16], "recomputed", sha(base)[:16], "equal", sha(plan) == sha(base))
for name, idx in (("node-0 field entry 2M+3", 2 * M + 3), ("node-5 field entry 2M+4M*5+3", 2 * M + 4 * M * 5 + 3), ("centre entry 0 (control)", 0)):
    for sgn in (1, -1):
        zh = zh0.copy()
        zh[idx] = np.nextafter(zh[idx], sgn * np.inf)
        p = s.plan(zh, zl0, 1e-30, 0.05)
        npts = sum(len(g) for g in plan)
        nd = sum(int((np.array(a) != np.array(b)).sum()) for a, b in zip(base, p)) if [len(a) for a in base] == [len(b) for b in p] else -1
        print(f"{name:32s} {'+' if sgn > 0 else '-'}1 ulp: plan sha {sha(p)[:16]} {'SAME' if sha(p) == sha(base) else 'DIFFERENT'}, points that differ {nd} of {npts}")
