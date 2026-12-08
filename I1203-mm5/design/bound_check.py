"""Noise-free fits of T0 c = -0.25: which OFF variants sit at a bound, per set (a variant at a bound makes the verdict OPEN).
From this folder: python -B -I bound_check.py   (reads ../fits/table_gamma.csv for the two anchors only)."""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["design_fit.py", "noise"]
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import design_fit as df  # noqa: E402

fg = df.fg
eps, gam = df.read_table(os.path.join(HERE, "..", "fits", "table_gamma.csv"))
g1 = float(gam[np.argmin(abs(eps - fg.ANCHORS[0]))])
g2 = float(gam[np.argmin(abs(eps - fg.ANCHORS[1]))])
T = fg.truths(g1, g2)[2]
print(T["name"], "noise-free")
for name in df.SETS:
    e = np.array(sorted(df.NINE + df.SETS[name]))
    y = np.array([T["f"](x) for x in e])
    f = df.all_fits_set(e, y)
    at = [(v["space"], v["emax"], round(v["emin"], 4), round(v["gamma0"], 3)) for v in f["off"] if v["at_bound"]]
    print(f"{name:3s} {len(at)} at a bound: {at}")
