"""Forecast inputs, before any fit on the new rows: the old 16 cells (rows of 972dbf4b, walk to W126) evaluated at the five D."""
import csv, json, os, sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1206r/hp")
import numpy as np
import formula_cut_lowD as L
import formula_cut_refit as R
from flint import arb, ctx
DS = ["3.00615625", "3.00609375", "3.00603125", "3.0059375", "3.00471875"]
rows, _ = L.build_rows(L.raw_dir())
scan = list(csv.DictReader(open(os.path.join(L.DATA, "formula_cut_lowD_scan.csv"))))
good = [(float(x["n_s"]), int(x["K"])) for x in scan if x["a"] == x["b"] == x["c"] == x["e"] == "1" and x["precision_valid"] == "1"]
sel = (-14.0, 64)
assert sel in good and len(good) == 16
vals = {}
for ns, K in good:
    ctx.prec = 1024
    T = R.basis(rows, ns, K, 1024)
    sf = R.System(rows, T, range(len(rows)), K, 1024)
    c = sf.solve()
    vals[(ns, K)] = [L.formula_at(c, ns, K, arb(float(D)), 1024) for D in DS]
    print(ns, K, flush=True)
out = []
for j, D in enumerate(DS):
    v0 = vals[sel][j]
    d = [float(vals[k][j] - v0) for k in good]
    out.append(dict(D=D, old_selected=v0.mid().str(15, radius=False), old_min_minus_sel=min(d), old_max_minus_sel=max(d), old_spread=max(d) - min(d)))
json.dump(out, open("/Users/nathan/Source/out-1206r/forecast_old.json", "w"), indent=1)
for o in out: print(o)
