"""Cross-checks of the recomputed g: (1) my x-march against hp's stored double-double stepper records (I926-mac, I933-win2);
(2) my tilted march (grid minimum) against hp's own `gap_min` of the same states (raw I1153-*), (3) the two charts at D 3.04315.
Writes results/g_crosscheck.md and results/g_crosscheck.csv."""
import csv, glob, json, os
import numpy as np
R = "/home/sprite/out1200"
mine = {}
for l in open(f"{R}/results/g/g_above.jsonl"):
    r = json.loads(l)
    mine[(r["state"], r["M"])] = r
hp = []
for fn in (f"{R}/raw/I926-mac/depth_M320.jsonl", f"{R}/raw/I933-win2/gap_M384.jsonl"):
    for l in open(fn):
        r = json.loads(l)
        if r.get("seg") == 6:
            hp.append((os.path.basename(fn), r))
rows1 = []
for fn, r in hp:
    key = (r["state"], r["M"])
    if key in mine:
        m = mine[key]
        hc = r.get("gap_cont", r.get("depth_cont")); hg = r.get("gap", r.get("depth"))
        rows1.append((r["state"], r["D"], r["M"], m["g_cont"], hc, m["g_cont"] - hc, m["g_grid"], hg, m["g_grid"] - hg))
# (2) tilted
recs = {}
for r in csv.DictReader(open(f"{R}/results/tilted_all_records.csv")):
    if r["converged"] == "True" and r["gap_min"] and r["tag"].replace(".json", ".npz") in {os.path.basename(p) for p in glob.glob(f"{R}/raw/I1153-*/*/*.npz")}:
        recs[r["tag"].replace(".json", ".npz")] = r
rows2 = []
for A in ("1.45e-3",):
    for l in open(f"{R}/results/g/g_below_A{A}.jsonl"):
        t = json.loads(l)
        if t["state"] in recs:
            h = float(recs[t["state"]]["gap_min"])
            rows2.append((t["state"], t["D"], t["M"], t["grid"], h, t["grid"] - h, t["cont"]))
with open(f"{R}/results/g_crosscheck.md", "w") as f:
    f.write("**(1) x-chart march against hp's stored stepper (double-double, its own plan)**\n\n| state | D | M | g cont (mine) | g cont (hp) | diff | g grid (mine) | g grid (hp) | diff |\n|---|---|---|---|---|---|---|---|---|\n")
    for r in rows1:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]:.9e} | {r[4]:.9e} | {r[5]:.1e} | {r[6]:.9e} | {r[7]:.9e} | {r[8]:.1e} |\n")
    f.write("\n**(2) tilted-chart march (grid minimum, my ξ samples) against hp's `gap_min` of the same state (hp's own plan)**\n\n| state | D | M | g grid (mine) | gap_min (hp) | diff | g cont (mine) |\n|---|---|---|---|---|---|---|\n")
    for r in sorted(rows2, key=lambda r: -r[1]):
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]:.9e} | {r[4]:.9e} | {r[5]:.1e} | {r[6]:.9e} |\n")
print(open(f"{R}/results/g_crosscheck.md").read())
print("max |diff| cont (1):", max(abs(r[5]) for r in rows1), " grid (1):", max(abs(r[8]) for r in rows1), " grid (2):", max(abs(r[5]) for r in rows2))
