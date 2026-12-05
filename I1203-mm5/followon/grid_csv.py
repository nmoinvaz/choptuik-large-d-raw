#!/usr/bin/env python3
"""#1203: every D_m root of the follow-on grid in one CSV, read from the roots' verdict rows.

    python3 -I grid_csv.py RAW_I1203_DIR OUT.csv [--partial] [--mutate=gamma|signchanges]

RAW_I1203_DIR is the I1203-mm5 folder. Columns: D, Mprime, lam, gamma, pivot_ratio, source. pivot_ratio is the smallest
D_m pivot ratio (smallest LU pivot over the largest) over the evaluations of that root's bracket search (the verdict row's
min_pivot_ratio); source is the verdict row's file, relative to the raw repository's root. Rows: D 3.05 (pilot, M' 96 and 128),
then 3.075, 3.1, 3.2, 3.3 (M' 96 and 128 each), where their records exist.
Checks (each can fail; exit 1 and no CSV when one does; a missing file fails unless --partial): the verdict is a bracket_root with one sign change, gamma = 1/lam to
1e-15, the pivot ratio is above 1e-20, the D in the row is the folder's D and its M' is the file's M'.
--mutate=gamma adds 1e-9 to the first gamma read and --mutate=signchanges sets D 3.05's M' 128 count to 2: each must fail."""
import csv
import json
import os
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mut = next((a[9:] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
ROOT, OUT = args[0], args[1]
FOLDERS = [(3.05, "pilot"), (3.075, "D3.075"), (3.1, "D3.1"), (3.2, "D3.2"), (3.3, "D3.3")]
FILES = [(96, "step2/root_m96.jsonl"), (128, "step3/root_m128.jsonl")]
rows, bad = [], []
for D, folder in FOLDERS:
    for M, rel in FILES:
        p = os.path.join(ROOT, folder, rel)
        if not os.path.exists(p):
            print(f"missing: {folder}/{rel}")
            if "--partial" not in sys.argv:
                bad.append(f"{folder}/{rel}: missing")
            continue
        v = [r for r in map(json.loads, open(p)) if r.get("kind") == "verdict" and r.get("test") == "bracket_root" and r.get("lam") is not None]
        if len(v) != 1:
            bad.append(f"{folder}/{rel}: {len(v)} verdict rows")
            continue
        v = v[0]
        if mut == "gamma" and not rows:                  # the first row read
            v = dict(v, gamma=v["gamma"] + 1e-9)
        if mut == "signchanges" and (D, M) == (3.05, 128):
            v = dict(v, n_signchanges=2)
        why = []
        if v["n_signchanges"] != 1:
            why.append(f"{v['n_signchanges']} sign changes")
        if abs(v["gamma"] - 1 / v["lam"]) > 1e-15:
            why.append(f"|gamma - 1/lam| {abs(v['gamma'] - 1 / v['lam']):.1e}")
        if not v["min_pivot_ratio"] > 1e-20:
            why.append(f"pivot ratio {v['min_pivot_ratio']:.1e}")
        if abs(v["D"] - D) > 1e-12 or v["M"] != M:
            why.append(f"row says D {v['D']} M' {v['M']}")
        if why:
            bad.append(f"{folder}/{rel}: " + ", ".join(why))
        rows.append([D, M, repr(v["lam"]), repr(v["gamma"]), repr(v["min_pivot_ratio"]), f"I1203-mm5/{folder}/{rel}"])
for b in bad:
    print("FAIL", b)
if bad:
    print(f"grid_csv{' --mutate=' + mut if mut else ''}: FAIL, no CSV written")
    sys.exit(1)
with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["D", "Mprime", "lam", "gamma", "pivot_ratio", "source"])
    w.writerows(rows)
print(f"{len(rows)} rows -> {OUT}")
for r in rows:
    print("  " + ", ".join(str(x) for x in r))
print(f"grid_csv{' --mutate=' + mut if mut else ''}: PASS")
