#!/usr/bin/env python3
"""Table of the h-scan from the JSON lines of scale_scan.txt and scan_*.txt, joined with the c1check verdicts.
usage: summarize.py LOGDIR"""
import glob, json, os, sys
d = sys.argv[1]
recs = []
for f in sorted(glob.glob(os.path.join(d, "scan2_*.txt"))):
    for line in open(f):
        if line.startswith("JSON "):
            recs.append(json.loads(line[5:]))
order = {"fund": 0, "exc1": 1, "exc2": 2}
recs.sort(key=lambda r: (order[r["name"][:4]], -float(r["h"])))
print("| centre | h | tol = c1_tol(h) | min over rows of the nov excess | in units of h | in units of tol | clean: max excess | centre point's excess over the centre set (max over rows) | min over rows and i of mid-column size ∣V∣ | nov fires |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in recs:
    h = float(r["h"]); ex = r["exN_min_over_rows"]; v = min(x["Vmin"] for x in r["rows"].values())
    cen = {"fund": "fundamental", "exc1": "excited 1", "exc2": "excited 2"}[r["name"][:4]]
    print(f"| {cen} | {r['h']} | {r['tol']:.1e} | {ex:.2e} | {ex / h:.3f} | {ex / r['tol']:.2f} | {r['exF_max_over_rows']:.1e} | {r['exC0_max_over_rows']:.1e} | {v:.3f} | {'yes' if ex > r['tol'] else '**no**'} |")
print()
print("| centre | row (∣u∣) | r_c (largest radius of the centre set) | eta_c (sup-norm dp error at the centre vs the validated midpoint) | exC0 (centre's excess over the centre set) | ∣V∣min |")
print("|---|---|---|---|---|---|")
seen = set()
for r in recs:
    cen = r["name"][:4]
    if cen in seen: continue
    seen.add(cen)
    for j, x in r["rows"].items():
        print(f"| {cen} | {j} ({x['rho']}) | {x['r_c']:.2e} | {x['eta_c']:.2e} | {x['exC0']:.1e} | {x['Vmin']:.3f} |")
