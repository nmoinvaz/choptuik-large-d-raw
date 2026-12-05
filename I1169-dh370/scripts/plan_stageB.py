"""Stage B, with the old build (powf planner): the plan for the stage A state, and the points that moved.
usage: plan_stageB.py <hp dir> <Ms> <dir with stage A's files>"""
import sys, json, math, numpy as np
sys.path.insert(0, sys.argv[1])
import highm_check as H
d = sys.argv[3]
res = {}
for M in [int(v) for v in sys.argv[2].split(",")]:
    st = np.load(f"{d}/state_M{M}.npz"); zh, zl = st["zh"], st["zl"]
    new = json.load(open(f"{d}/plan_new_M{M}.json"))
    m = H.load(H.source_for(M))[2]
    s = H.make_solver(m["D"], M, nodes=m["nodes"], kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=1)
    old = [list(map(float, g)) for g in s.plan(zh, zl, 1e-30, 0.05)]
    json.dump(old, open(f"{d}/plan_old_M{M}.json", "w"))
    shape = [len(g) for g in old] == [len(g) for g in new]
    pts = sum(len(g) for g in new)
    moved = []; first_moved = []
    if shape:
        for i, (go, gn) in enumerate(zip(old, new)):
            for j, (a, b) in enumerate(zip(go, gn)):
                if a != b:
                    ulps = (b - a) / math.ulp(a)
                    moved.append((i, j, ulps))
    res[M] = dict(segs_old=len(old), segs_new=len(new), same_shape=shape, points=pts, steps=pts - len(new),
                  moved=len(moved), max_ulp=max((abs(u) for _, _, u in moved), default=0.0),
                  first_in_seg=sum(1 for _, j, _ in moved if j == 1))
    print(f"M {M}: points {pts}, steps {pts - len(new)}, same shape {shape}, moved points {len(moved)}"
          f" ({100 * len(moved) / max(pts, 1):.0f}%), largest {res[M]['max_ulp']:.1f} ulps of the point", flush=True)
json.dump(res, open(f"{d}/plan_moved.json", "w"), indent=1)
