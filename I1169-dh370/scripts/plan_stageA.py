"""Stage A, with the new build: per M, the state of the ref check (exact resample) and the plan this build makes for it.
usage: plan_stageA.py <hp dir> <Ms> <out dir>"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1])
import highm_check as H
out = sys.argv[3]
for M in [int(v) for v in sys.argv[2].split(",")]:
    s, zh, zl, m = H.solver_at(M, 1)
    segs = [list(map(float, g)) for g in s.get_segs()]
    np.savez(f"{out}/state_M{M}.npz", zh=zh, zl=zl)
    json.dump(segs, open(f"{out}/plan_new_M{M}.json", "w"))
    print(f"M {M}: {len(segs)} segments, {sum(len(g) - 1 for g in segs)} steps", flush=True)
