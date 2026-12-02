#!/usr/bin/env python3
"""#1153: the numbers of the design note as CSVs, from probes 1-3 and the stored records they rest on.

    python3 p4_summary.py I1153_DIR TANGENCY_LOG LEG_POINTS_JSONL [--mutate]

I1153_DIR is this folder (p1_*/valley_fit.json, p2/*.json). TANGENCY_LOG is raw I926-mac/tangency_M320.log (its
first line "tangency: D_star ... slope ...", the line through the three lowest M 320 gaps); LEG_POINTS_JSONL is raw
I945-win2/leg/leg_points.jsonl (the D 3.04315 solves on win2, 10 threads: seconds, iterations, plan steps).
Writes into I1153_DIR:
  valley_shape.csv  probe 1 per state: gap, x_v, the curvatures alpha (in x) and beta (in theta, per rad^2), the
                    theta-mean of c - x at x_v and its smallest over the segment, the end check
  tilt_runs.csv     probe 2 per run: steps, the end difference, the p coefficient's smallest margin
  oval.csv          the sonic oval below the closing, *estimate*: gap g(D) = slope (D - D_star) continued below
                    D_star, half-widths sqrt(-g/alpha) in x and sqrt(-g/beta) in theta (with alpha, beta of the
                    3.04315 state), in tau the latter over omega, and the tilt the p equation then needs,
                    omega h' beta >= -g
  cost.csv          the cost of one D 3.04315 point now (win2's records) and, *estimate*, with the valley segment's
                    plan cut by probe 2's step ratio (DOP853, tilted against untilted, same state and rtol)
Checks (exit 1 on failure): the probe-1 end checks pass and the shifted-equations control fails; probe 2's tilted
runs pass, the chart-less control fails, and the M 384 end difference is below the M 320 one (the truncation reading
of the difference). --mutate swaps the M 320 and M 384 tilted runs, so the last check must fail.
"""
import csv
import json
import math
import os
import re
import sys

d, tang, legp = sys.argv[1:4]
mutate = "--mutate" in sys.argv


def write(name, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(os.path.join(d, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)


ok = True
fits = {}
rows = []
for sub in ("p1_D3.043350", "p1_D3.043150", "p1_D3.043350_mutate_shift"):
    f = json.load(open(os.path.join(d, sub, "valley_fit.json")))
    fits[sub] = f
    want = f["mutate"] == "none"
    ok &= f["end_ok"] == want
    rows.append(dict(run=sub, D=f["D"], D_eq=f["D_eq"], M=f["M"], segment=f"{f['segment'][0]}-{f['segment'][1]}",
                     plan_steps=f["steps"], gap=f"{f['gap']:.6e}", x_v=f"{f['x_v']:.6f}", theta_index_v=f["theta_index_v"],
                     alpha=f"{f['alpha']:.2f}", beta_per_rad2=f"{f['beta']:.5f}",
                     mean_c_minus_x_at_xv=f"{f['mean_c_minus_x_at_xv']:.5f}",
                     mean_c_minus_x_min_over_segment=f"{f['mean_c_minus_x_min_over_segment']:.5f}",
                     frac_theta_below_1e3=f["frac_theta_below_1e3_at_xv"], frac_theta_below_1e4=f["frac_theta_below_1e4_at_xv"],
                     end_mismatch=f"{f['end_mismatch']:.2e}", end_ok=f["end_ok"], as_expected=f["end_ok"] == want))
write("valley_shape.csv", rows)

p2 = {os.path.basename(p)[:-5]: json.load(open(os.path.join(d, "p2", p))) for p in sorted(os.listdir(os.path.join(d, "p2")))
      if p.endswith(".json")}
rows = []
for k, r in p2.items():
    rows.append(dict(run=k, D=r["D"], M=r["M"], A=r["A"], kappa=r["kappa"], rtol=r["rtol"], mutate=r["mutate"],
                     status=r["status"], steps=r["steps"], hp_plan_steps=r["plan_steps_in_segment"],
                     xi_end=f"{r['xi_end']:.6f}", end_rel_max=f"{r['end_rel_max']:.2e}",
                     margin_min=f"{r['margin_min']:.3e}", omega_hprime_max=f"{r['omega_hprime_max']:.3e}",
                     omega_hprime_min=f"{r['omega_hprime_min']:.3e}", passed=r["passed"]))
write("tilt_runs.csv", rows)
for k, r in p2.items():
    if k.startswith("tilt"):
        ok &= r["passed"]
ok &= not p2["nochart_D3.043150"]["passed"]
e320, e384 = p2["tilt_D3.043150"]["end_rel_max"], p2["tilt_D3.043150_M384"]["end_rel_max"]
if mutate:
    e320, e384 = e384, e320
trunc = e384 < e320
ok &= trunc
print(f"tilted end difference M 320 {e320:.2e}, M 384 {e384:.2e}: {'falls' if trunc else 'does NOT fall'} with M")

m = re.search(r"tangency: D_star ([\d.]+) from 3 states, slope ([\d.]+)", open(tang).read())
Dstar, slope = float(m[1]), float(m[2])
f = fits["p1_D3.043150"]
rows = []
for D in (3.0430, 3.0425, 3.035, 3.03, 3.025, 3.02):
    g = slope * (D - Dstar)
    dx, dth = math.sqrt(-g / f["alpha"]), math.sqrt(-g / f["beta"])
    rows.append(dict(D=D, gap_line=f"{g:.3e}", half_width_x=f"{dx:.2e}", half_width_theta_rad=f"{dth:.3f}",
                     half_width_theta_grid_points=f"{dth * f['M'] / math.pi:.1f}", half_width_tau=f"{dth / f['omega']:.4f}",
                     tilt_needed_omega_hprime=f"{-g:.2e}", mean_c_minus_x_3p04315=f"{f['mean_c_minus_x_min_over_segment']:.4f}",
                     source=f"line D_star {Dstar}, slope {slope} (I926-mac tangency, last 3); alpha, beta of 3.04315 M 320"))
write("oval.csv", rows)

recs = [json.loads(x) for x in open(legp) if x.strip()]
ratio = {320: p2["tilt_D3.043150"]["steps"] / p2["notilt_D3.043150"]["steps"],
         384: p2["tilt_D3.043150_M384"]["steps"] / p2["notilt_D3.043150_M384"]["steps"]}
valley = {320: p2["tilt_D3.043150"]["plan_steps_in_segment"], 384: p2["tilt_D3.043150_M384"]["plan_steps_in_segment"]}
rows = []
for r in recs:
    M = r["M"]
    if not r.get("steps") or r["F"] > 1e-20 or r["steps"] <= valley[M]:  # the records on the stored states' plans
        continue
    per = r["seconds"] / (r["its"] * r["steps"])
    outside = r["steps"] - valley[M]
    est_steps = outside + valley[M] * ratio[M]
    rows.append(dict(D=r["D"], M=M, F=f"{r['F']:.2e}", its=r["its"], seconds=f"{r['seconds']:.0f}", plan_steps=r["steps"],
                     valley_plan_steps_stored_state=valley[M], s_per_step_iteration=f"{per:.3f}",
                     tilt_step_ratio_dop853=f"{ratio[M]:.3f}", est_plan_steps_tilted=f"{est_steps:.0f}",
                     est_seconds_tilted_same_its=f"{est_steps * per * r['its']:.0f}", threads=r["threads"],
                     note="estimate: plan steps scaled by probe 2's DOP853 ratio; Taylor steps may scale otherwise"))
write("cost.csv", rows)
print("PASS" if ok else "FAIL", "(mutated)" if mutate else "")
sys.exit(0 if ok else 1)
