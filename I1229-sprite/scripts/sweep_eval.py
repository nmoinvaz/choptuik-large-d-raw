"""sweep_eval.py: for each single-row control csv (runs/sweep/*.csv and runs/delta_series_mut_239.5.csv): the 14 items of
proposed_readme and series_rows against the OLD quoted values (check_numbers.evaluate's numeric rule), and the series values."""
import csv
import glob
import json
import os
import subprocess
import sys

OUT = os.path.expanduser("~/out1229")
PY = os.path.expanduser("~/venv/bin/python")
sys.path.insert(0, os.path.expanduser("~/w1229/hp"))
import mpmath as mp  # noqa: E402
import dd_parts  # noqa: E402

mp.mp.dps = 40
files = sorted(glob.glob(f"{OUT}/runs/sweep/delta_series_mut_*.csv")) + [f"{OUT}/runs/delta_series_mut_239.5.csv"]
base = {(r["D"], r["use"]): r for r in csv.DictReader(open(f"{OUT}/runs/delta_series_base.csv"))}
fix = {(r["D"], r["use"]): r for r in csv.DictReader(open(os.path.expanduser("~/w1229/hp/data/delta_series.csv")))}
tot = lambda r: dd_parts.total(r, dd_parts.DD)  # noqa: E731
rows = []
for f in files:
    tag = os.path.basename(f)[len("delta_series_mut_"):-4]
    if tag == "239.5":
        tag = "239.5140625"
    tree = f"{OUT}/trees/sw_{tag}"
    if not os.path.exists(tree):
        subprocess.run([PY, f"{OUT}/scripts/mktree.py", f"{OUT}/tree_base", tree, f], check=True)
    js = f"{OUT}/runs/sweep_items_{tag}.json"
    subprocess.run([PY, f"{OUT}/scripts/eval_two.py", tree, f"--json={js}"], check=True, capture_output=True)
    items = json.load(open(js))
    m = {(r["D"], r["use"]): r for r in csv.DictReader(open(f))}
    # the fraction of the fix -> old shift that this single row restores, at the four values
    frac = {}
    for k in (("250.0", "row"), ("300.0", "row"), ("400.0", "row"), ("inf", "limit")):
        full = tot(base[k]) - tot(fix[k])
        part = tot(m[k]) - tot(fix[k])
        frac[k[0]] = float(part / full)
    rows.append((tag, sum(i["ok"] for i in items), [i["label"] + " " + i["check"] for i in items if i["ok"]], frac,
                 {k[0]: float(m[k]["E"]) for k in (("250.0", "row"), ("inf", "limit"))}))
print("| rounded row | items passing (of 14) | fraction of (old - fix) restored: D250, D300, D400, limit |")
print("|---|---|---|")
for tag, n, which, frac, E in sorted(rows, key=lambda t: float(t[0])):
    print(f"| {tag} | {n}{' (' + '; '.join(which) + ')' if which else ''} | " + ", ".join(f"{frac[k]:+.2f}" for k in ("250.0", "300.0", "400.0", "inf")) + " |")
print()
print("rows with at least one item restored:", [t[0] for t in rows if t[1] > 0])
