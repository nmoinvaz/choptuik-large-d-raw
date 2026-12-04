"""Plan (model::plan_path, Solver.plan) on this machine against stored plans.

A: the stored input of anm-mac/jets_inputs (Mac), plan recomputed here, compared point by point with the stored plan.
B: highm_check.solver_at(M) own plan (resample here), hash of the concatenated segs as ref_hashes puts it, against the
   hashes in T81/ref_main.json (Mac) and T45-win/scratch/t45/diag/ref_new.json (Windows).
    python plan_probe.py <hp dir> <raw dir> <out.json> [Ms for B]
"""
import json, sys, os, time
import numpy as np
hp, raw, out = sys.argv[1:4]
sys.path.insert(0, hp)
import highm_check as H
import hpkernel
res = {"hpkernel": hpkernel.__file__}
ref = json.load(open(f"{raw}/anm-mac/jets_inputs/jets_inputs.json"))
inp = np.load(f"{raw}/anm-mac/jets_inputs/jets_inputs_inputs.npz")
A = {}
for M in (32, 48, 64):
    plan = ref["plans"][str(M)]
    s, _, _, m = H.solver_at(M, 1, segs=plan)
    zh, zl = np.ascontiguousarray(inp[f"zh_{M}"]), np.ascontiguousarray(inp[f"zl_{M}"])
    t0 = time.time()
    mine = s.plan(zh, zl, 1e-30, 0.05)
    dt = time.time() - t0
    nseg = len(plan)
    shape_eq = [len(a) for a in plan] == [len(b) for b in mine]
    ndiff = 0
    npts = sum(len(a) for a in plan)
    maxulp = 0.0
    nsegdiff = 0
    first = None
    if shape_eq:
        for i, (a, b) in enumerate(zip(plan, mine)):
            a, b = np.array(a), np.array(b)
            d = a != b
            if d.any():
                nsegdiff += 1
                ndiff += int(d.sum())
                ulp = np.abs(a[d] - b[d]) / np.spacing(np.abs(a[d]))
                maxulp = max(maxulp, float(ulp.max()))
                if first is None:
                    first = (i, int(np.argmax(d)))
    A[M] = dict(segs=nseg, points=npts, shape_equal=shape_eq, points_differ=ndiff, segs_differ=nsegdiff,
                max_ulp_of_x=maxulp, first_diff=first, seconds=round(dt, 1),
                stored_plan_is_own_state=bool(M == m["M"] and m.get("segs")), sha_mine=H.sha(np.concatenate([np.asarray(g) for g in mine])),
                sha_stored=H.sha(np.concatenate([np.asarray(g) for g in plan])))
    print("A", M, A[M], flush=True)
res["A"] = A
mac = json.load(open(f"{raw}/T81/ref_main.json"))
win = json.load(open(f"{raw}/T45-win/scratch/t45/diag/ref_new.json"))
B = {}
Ms = [int(v) for v in (sys.argv[4] if len(sys.argv) > 4 else "8,16,32,48,64,80,96,128").split(",")]
for M in Ms:
    t0 = time.time()
    s, zh, zl, m = H.solver_at(M, 1)
    own = bool(M == m["M"] and m.get("segs"))
    h = H.sha(np.concatenate([np.asarray(g) for g in s.get_segs()]))
    r = dict(plan_source="state's stored plan" if own else "computed here (plan_path)", steps=sum(len(g) - 1 for g in s.get_segs()),
             sha_here=h[:16], sha_mac=mac.get(str(M), {}).get("segs", "-")[:16], sha_win=win.get(str(M), {}).get("segs", "-")[:16],
             seconds=round(time.time() - t0, 1))
    r["here_eq_mac"] = h[:16] == r["sha_mac"]
    r["here_eq_win"] = h[:16] == r["sha_win"]
    B[M] = r
    print("B", M, r, flush=True)
res["B"] = B
json.dump(res, open(out, "w"), indent=1)
