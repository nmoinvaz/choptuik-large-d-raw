"""Collect the converged tilted-chart state records (#1153) from the raw-data repository into one CSV.
Usage: collect_tilted.py RAW_DIR OUT_CSV
Reads every pilot/*.json and m384/*.json record; keeps converged ones (|F| <= 1e-12 or reason tol/floor)."""
import csv, glob, json, os, sys

raw, out = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(f"{raw}/I1153-dh610/pilot/*.json") + glob.glob(f"{raw}/I1153-macm3/m384/*.json"))
rows = []
for f in files:
    try:
        r = json.load(open(f))
    except Exception as e:
        continue
    if not isinstance(r, dict) or "D" not in r or "Delta_str" not in r:
        continue
    fin = r.get("final") or {}
    rows.append(dict(
        file=os.path.relpath(f, raw), D=r["D"], M=r["M"], A=r.get("A"), converged=r.get("converged"), reason=r.get("reason"),
        F=r.get("F"), Delta=r["Delta_str"], Delta0=r.get("Delta0"), mutate=r.get("mutate"),
        steps_tilted=r.get("steps_tilted"), own_plan=r.get("own_plan_steps"), newton_calls=r.get("newton_calls"),
        margin_min=fin.get("margin_min", r.get("margin_min")), gap_min=fin.get("gap_min", r.get("gap_min")),
        gap_xi=fin.get("gap_xi"), gap_theta_index=fin.get("gap_theta_index"), mean_min=fin.get("mean_min", r.get("mean_min")),
        end_rel=fin.get("end_rel", r.get("end_rel")), rev=r.get("rev"), wall_s=r.get("wall_s"), tag=os.path.basename(f)))
w = csv.DictWriter(open(out, "w", newline=""), fieldnames=list(rows[0].keys()))
w.writeheader()
w.writerows(rows)
print(len(rows), "records ->", out)
