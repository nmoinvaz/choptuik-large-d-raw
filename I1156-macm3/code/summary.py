#!/usr/bin/env python3
"""#1156 stage 1: the tables of the diagnosis from the runs in RUN_DIR (vac_run.py, spec_op.py, energy_loc.py).

    python3 summary.py RUN_DIR OUT_DIR [--mutate]

Writes OUT_DIR/vac_runs.csv (every near-vacuum run), gate.csv (gate G per cure tried: g at dx 2e-4 or 1e-4 over g at
dx 4e-4 for the same code and options, bar 10%), bitsens.csv (each pair of runs whose A differ by 1e-9: the largest
difference of their central signals over the largest signal, for t < 4 and t >= 4). Checks (exit 1 on failure):
(C) the unmodified code reproduces #358's values (vacuum.csv of raw I358-macm3: g 1749619.6028943907 at D 30.068824,
dx 2e-4, and 1733.0864828376111 at D 20.043653, dx 1e-4) to 1e-12, and fails G at both; (B) the bit-sensitivity test
separates: below 1e-3 for the pair at D 20.043653, dx 4e-4 (where the code converges) and above 0.5 for the others;
(E) the copy with per-step noise at eta 0 reproduces the unmodified run bit for bit. --mutate swaps the D 20 pairs'
roles in (B), which must then fail.
"""
import csv
import glob
import json
import os
import sys

import numpy as np

run_dir, out = sys.argv[1:3]
mutate = "--mutate" in sys.argv
os.makedirs(out, exist_ok=True)


def write(name, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(os.path.join(out, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)


runs = {}
for f in sorted(glob.glob(os.path.join(run_dir, "vac_*.json"))):
    tag = os.path.basename(f)[4:-5]
    runs[tag] = json.load(open(f))
write("vac_runs.csv", [dict(tag=k, **{x: v[x] for x in ("D", "dx", "A", "eps", "cfl", "width", "noise", "status", "g",
                                                         "t_g", "late_rate", "ell_collapse_sha256", "matter")
                                      if x in v}) for k, v in runs.items()])
ok = True
# (C) the control reproduces #358 and fails G
c30, c20 = runs["D30_dx2e-4_main"]["g"], runs["D20_dx1e-4_main"]["g"]
ok &= abs(c30 / 1749619.6028943907 - 1) < 1e-12 and abs(c20 / 1733.0864828376111 - 1) < 1e-12
gate = []
for cure, tag2, tag4 in (("none (main 308b7136)", "D20_dx2e-4_main", "D20_dx4e-4_main"),
                         ("none (main 308b7136)", "D20_dx1e-4_main", "D20_dx4e-4_main"),
                         ("none (main 308b7136)", "D30_dx2e-4_main", "D30_dx4e-4_main"),
                         ("none (main 308b7136)", "D30_dx1e-4_main", "D30_dx4e-4_main"),
                         ("dissipation eps 0.9", "D30_dx2e-4_eps0.9", "D30_dx4e-4_eps0.9"),
                         ("dissipation eps 0.9", "D30_dx1e-4_eps0.9", "D30_dx4e-4_eps0.9"),
                         ("centre closure F3", "D30_dx2e-4_F3", "D30_dx4e-4_F3"),
                         ("centre closure F3", "D30_dx1e-4_F3", "D30_dx4e-4_F3"),
                         ("width 2 data (not a cure; smoothness)", "D30_dx2e-4_w2", "D30_dx4e-4_w2"),
                         ("width 2 data (not a cure; smoothness)", "D30_dx1e-4_w2", "D30_dx4e-4_w2")):
    a, b = runs[tag2], runs[tag4]
    ratio = a["g"] / b["g"]
    gate.append(dict(cure=cure, D=a["D"], dx=a["dx"], g=f"{a['g']:.4e}", g_dx4e4=f"{b['g']:.4e}", ratio=f"{ratio:.4e}",
                     bar="within 10%", result="PASS" if abs(ratio - 1) <= 0.1 else "FAIL"))
write("gate.csv", gate)
ok &= all(r["result"] == "FAIL" for r in gate  # the unmodified code fails G at #358's two points and beyond
          if r["cure"].startswith("none") and (r["dx"] < 2e-4 or r["D"] > 25))
# (B) bit sensitivity
pairs = [("D20_dx4e-4_main", "D20_dx4e-4_Ab", "deterministic"), ("D20_dx1e-4_main", "D20_dx1e-4_Ab", "noise"),
         ("D30_dx2e-4_main", "D30_dx2e-4_Ab", "noise"), ("D30_dx2e-4_w2", "D30_dx2e-4_w2_Ab", "noise")]
if mutate:
    pairs[0], pairs[1] = (pairs[1][0], pairs[1][1], "deterministic"), (pairs[0][0], pairs[0][1], "noise")
bs = []
for ta, tb, expect in pairs:
    a = np.load(os.path.join(run_dir, f"vac_{ta}_central.npy"))
    b = np.load(os.path.join(run_dir, f"vac_{tb}_central.npy"))
    Aa, Ab = runs[ta]["A"], runs[tb]["A"]
    t = a[:-1, 0]
    va = np.diff(a[:, 1]) / np.diff(a[:, 0]) / Aa
    vb = np.diff(b[:, 1]) / np.diff(b[:, 0]) / Ab
    row = dict(run_a=ta, run_b=tb, A_a=Aa, A_b=Ab)
    for nm, m in (("t_lt_4", t < 4.0), ("t_ge_4", t >= 4.0)):
        row[f"reldiff_{nm}"] = f"{np.abs(va[m] - vb[m]).max() / np.abs(va[m]).max():.3e}"
    worst = max(float(row["reldiff_t_lt_4"]), float(row["reldiff_t_ge_4"]))
    row["expected"] = expect
    row["as_expected"] = (worst < 1e-3) if expect == "deterministic" else (worst > 0.5)
    ok &= row["as_expected"]
    bs.append(row)
write("bitsens.csv", bs)
# (E) the noise copy at eta 0 is the unmodified code
ok &= runs["D30_dx2e-4_step0"]["g"] == c30
for r in gate:
    print(r)
for r in bs:
    print(r)
print("PASS" if ok else "FAIL", "(mutated)" if mutate else "")
sys.exit(0 if ok else 1)
