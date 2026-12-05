#!/usr/bin/env python3
# Collect per-state and per-call records of #1153's tilted-chart march from the raw clone.
# usage: collect.py RAWROOT OUTDIR
import json, glob, os, sys, csv, re
raw, out = sys.argv[1], sys.argv[2]
states = []
calls = []
for folder in ["I1153-dh610/pilot", "I1153-macm3/m384", "I1153-dh610/pilot/diag"]:
    for jf in sorted(glob.glob(f"{raw}/{folder}/*.json")):
        b = os.path.basename(jf)
        if "valley_fit" in b: continue
        try:
            j = json.load(open(jf))
        except Exception as e:
            continue
        if "D" not in j or "M" not in j or "reason" not in j: continue
        jl = jf[:-5] + ".jsonl"
        rows = [json.loads(l) for l in open(jl)] if os.path.exists(jl) else []
        tj = [r.get("t_jac") for r in rows if r.get("t_jac") is not None]
        tc = [r.get("t_call") for r in rows if r.get("t_call") is not None]
        st = dict(file=os.path.relpath(jf, raw), D=j["D"], M=j["M"], A=j.get("A"), converged=j.get("converged"),
                  reason=j.get("reason"), Delta=j.get("Delta"), F_start=j.get("F_start"), F_end=j.get("F"),
                  newton_calls=j.get("newton_calls"), steps_tilted=j.get("steps_tilted"),
                  own_plan=j.get("own_plan_steps"), wall_s=j.get("wall_s"), threads=j.get("threads"),
                  margin_min=j.get("margin_min"), gap_min=j.get("gap_min"), mean_min=j.get("mean_min"),
                  final_margin=(j.get("final") or {}).get("margin_min"),
                  final_gap=(j.get("final") or {}).get("gap_min"),
                  t_call_list=";".join(f"{x:.0f}" for x in tc), n_calls=len(tc),
                  t_call_mean=(sum(tc)/len(tc) if tc else None),
                  rev=j.get("rev"), replan=j.get("replan"))
        states.append(st)
        for r in rows:
            if r.get("t_call") is not None:
                calls.append(dict(file=os.path.relpath(jf, raw), D=j["D"], M=j["M"], it=r["it"], F=r["F"], steps=r.get("steps"),
                                  t_call=r.get("t_call"), t_jac=r.get("t_jac"), t_lu=r.get("t_lu"), lam=r.get("lam"),
                                  margin=r.get("margin_min"), load=r.get("load"), rss=r.get("rss_mb"), dz=r.get("dz")))
def wr(name, rows):
    if not rows: return
    keys = list(rows[0].keys())
    with open(f"{out}/{name}", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
wr("states.csv", states); wr("calls.csv", calls)
print(len(states), "states,", len(calls), "calls")
