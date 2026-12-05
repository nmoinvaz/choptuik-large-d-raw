#!/usr/bin/env python3
"""#1221: the report's tables from tail_rows.csv, planted_1221.json, real_1221.json, controls_1221.json (no new fits).

    ~/venv/bin/python -I tables.py > tables_1221.md
"""
import csv
import json
import os

H = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(H, "tail_rows.csv"))))
pl = json.load(open(os.path.join(H, "planted_1221.json")))
re_ = json.load(open(os.path.join(H, "real_1221.json")))
co = json.load(open(os.path.join(H, "controls_1221.json")))
S = re_["scenarios"]
print("### A. The 16 rows (extract_tail.py: `python3 -I extract_tail.py ~/raw1221 tail_rows.csv`)\n")
print("| D | machine | T (1e-16) | T_M (M 32→48 step, h13) | h15 / T | err_sum | E at D |\n|---|---|---|---|---|---|---|")
Emap = {n["D_str"]: n["E"] for n in re_["need"]}
for r in rows:
    h15 = float(r["h15"]) / float(r["T"])
    print(f"| {r['D_str']} | {r['machine']} | {float(r['T']) / 1e-16:+.6f} | {float(r['T_M']):+.2e} | {h15:.4f} | {float(r['err_sum']):.2e} | {Emap[r['D_str']]:.3e} |")
print("\n### B. Leave-one-out (real_1221.json: `python3 -I real.py ~/w1221 predict_E.csv planted_1221.json real_1221.json`)\n")
print("| D | miss = pred − T | E | m = miss/E | bar u | z_u = miss/u | z_σ = miss/err_sum | central |\n|---|---|---|---|---|---|---|---|")
for s in S:
    if s["kind"] == "loo":
        print(f"| {s['D_str']} | {s['miss']:+.2e} | {s['E']:.2e} | {s['m']:.2e} | {s['u']:.2e} | {s['z_u']:.3g} | {s['z_sigma']:.3g} | {s['central'][0]} c{s['central'][1]} K{s['central'][2]} |")
print("\n### C. Extrapolation matrix: fit on rows with D ≥ D_c, predict each row below D_c\n")
print("| D_c | target D | gap D_c(lowest used)−D | n fit | miss | E | m = miss/E | bar u | u/E | z_u | z_σ |\n|---|---|---|---|---|---|---|---|---|---|---|")
for s in S:
    if s["kind"] == "cell":
        dc = s["name"].split()[2]
        print(f"| {dc} | {s['D_str']} | {s['gap']:.1f} | {s['n_fit']} | {s['miss']:+.2e} | {s['E']:.2e} | {s['m']:.2e} | {s['u']:.2e} | {s['u'] / s['E']:.3g} | {s['z_u']:.3g} | {s['z_sigma']:.3g} |")
print("\n### D. The targets, fit on all 16 rows\n")
print("| D* | T_pred | h (spread over candidates) | s (propagated, σ = err_sum) | F | bar u = F·max(h,s) | E | u/E | \\|T_pred\\|/E | 0.1E/\\|T_pred\\| |\n|---|---|---|---|---|---|---|---|---|---|")
for s in S:
    if s["kind"] == "target":
        print(f"| {s['D_str']} | {s['pred']:+.5e} | {s['h']:.2e} | {s['s']:.2e} | {s['F']:.2f} | {s['u']:.2e} | {s['E']:.3e} | {s['bar_over_E']:.4f} | {s['T_over_E']:.3f} | {s['need_rel']:.4f} |")
print("\nSpread over data subsets (T_pred in 1e-16, rows with D ≥ D_c; `controls.py`):\n")
print("| D_c | n rows | 187.5 | 179.5 | 150 |\n|---|---|---|---|---|")
for dc, d in co["subsets"].items():
    print(f"| {dc} | {d['187.5']['n_fit']} | " + " | ".join(f"{d[t]['pred'] / 1e-16:+.5f}" for t in ('187.5', '179.5', '150')) + " |")
print("\nExact-rational Lagrange through the lowest m rows (second implementation; T in 1e-16):\n")
print("| variable, m | 187.5 | 179.5 | 150 |\n|---|---|---|---|")
for k, v in co["lagrange"].items():
    print(f"| {k} | " + " | ".join(f"{v[t] / 1e-16:+.5f}" for t in ('187.5', '179.5', '150')) + " |")
print("\n### E. Planted truth at the targets (seeds 1–40; F from seeds 1–20, coverage on 21–40; σ = err_sum)\n")
print("| truth | D* | F | coverage at F | coverage at F/10 | rms error | median bar max(h,s) | rms error / E |\n|---|---|---|---|---|---|---|---|")
Et = {"187.5": 5.59056891402231e-17, "179.5": 1.1897126093807326e-16, "150": 2.265432932749273e-15}
for tn in ("P1", "P2", "P3", "P4"):
    for t in ("187.5", "179.5", "150"):
        c = pl["err_sum"]["cal"][f"{tn}|target {t}"]
        print(f"| {tn} | {t} | {c['F']:.2f} | {c['cover']:.2f} | {c['cover_tight']:.2f} | {c['err_rms']:.2e} | {c['bar_med']:.2e} | {c['err_rms'] / Et[t]:.4f} |")
print("\nSame, σ = 1e-25:\n")
print("| truth | D* | F | coverage at F | coverage at F/10 | rms error | rms error / E |\n|---|---|---|---|---|---|---|")
for tn in ("P1", "P2", "P3", "P4"):
    for t in ("187.5", "179.5", "150"):
        c = pl["1e-25"]["cal"][f"{tn}|target {t}"]
        print(f"| {tn} | {t} | {c['F']:.2f} | {c['cover']:.2f} | {c['cover_tight']:.2f} | {c['err_rms']:.2e} | {c['err_rms'] / Et[t]:.2e} |")
n_cov = sum(1 for k, c in pl["err_sum"]["cal"].items() if not k.startswith("P4") and c["cover"] < 0.9)
print(f"\nScenarios (P1–P3, 34 each, σ = err_sum) with coverage below 90%: {n_cov}. Same at σ = 1e-25: "
      f"{sum(1 for k, c in pl['1e-25']['cal'].items() if not k.startswith('P4') and c['cover'] < 0.9)}.")
print("\n### F. Controls (`controls.py`)\n")
print("| control | result |\n|---|---|")
m = co["mutate"]
print(f"| mutate: D {m['row']} moved by {m['shift']:+.3e} | LOO z_u {m['unmutated']['z_u']:.2e} → {m['mutated']['z_u']:.1f}; fires {m['fires']} |")
sg = co["sign"]
print(f"| sign: planted P2, row {sg['row']} flipped, 40 seeds | LOO z_u min {sg['z_min']:.0f}, median {sg['z_median']:.0f}; fires in {sg['n_fire']}/40 |")
print("\nTight sweep (post hoc): coverage on seeds 21–40 of P1, P2, P3 with the bar divided by d:\n")
print("| D* | d=1 | d=10 | d=30 | d=100 | d=300 |\n|---|---|---|---|---|---|")
for t, row in co["tight_sweep"].items():
    print(f"| {t} | " + " | ".join("/".join(f"{x:.2f}" for x in row[d]) for d in ("1", "10", "30", "100", "300")) + " |")
print("\n### G. The precision the 0.1 E bar needs (0.1 E/|T|) against the leave-one-out miss/|T| (rows with E)\n")
print("| D | \\|T\\| (1e-16) | E | needed 0.1 E/\\|T\\| | LOO miss/\\|T\\| | LOO miss/(0.1 E) |\n|---|---|---|---|---|---|")
loo = {s["D_str"]: s for s in S if s["kind"] == "loo"}
for nd in re_["need"]:
    s = loo[nd["D_str"]]
    print(f"| {nd['D_str']} | {abs(nd['T']) / 1e-16:.5f} | {nd['E']:.3e} | {nd['need_rel']:.3e} | {abs(s['miss']) / abs(nd['T']):.2e} | {abs(s['miss']) / (0.1 * nd['E']):.2e} |")
