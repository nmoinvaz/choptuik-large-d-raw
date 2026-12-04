"""P0: the band's rows in hp/data/delta_all.csv, and the weak-pivot rule re-evaluated from the stored pivots.
Usage: p0_band_counts.py delta_all.csv p1_pmin.csv"""
import csv, sys, collections
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1])))
f = lambda x: float(x) if x not in ("", None) else float("nan")
print("rows in the table: %d" % len(rows))
wp = [r for r in rows if r["err_kind"] == "weak pivot"]; fx = [r for r in rows if r["err_kind"] == "fits extrapolated"]
print("weak pivot rows, whole table: %d, D %.4f..%.4f, err %.1e..%.1e" % (len(wp), min(f(r["D"]) for r in wp), max(f(r["D"]) for r in wp), min(f(r["err"]) for r in wp), max(f(r["err"]) for r in wp)))
print("fits extrapolated rows, whole table: %d, D %.4f..%.4f, err %.1e..%.1e" % (len(fx), min(f(r["D"]) for r in fx), max(f(r["D"]) for r in fx), min(f(r["err"]) for r in fx), max(f(r["err"]) for r in fx)))
print("  (issue #1177 says 127 + 26 = 153 rows 'in D 253-260': the 127 span D 246.26-259.90)")
for lo, hi in [(246.0, 253.0), (253.0, 260.0), (260.0, 1e9)]:
    b = [r for r in rows if lo <= f(r["D"]) < hi and r["kind"] in ("chain_fit", "series", "chain")]
    c = collections.Counter((r["kind"], r["err_kind"]) for r in b)
    big = sum(1 for r in b if f(r["err"]) > 1e-6)
    print("D in [%g, %g): %d rows with kind chain_fit/series/chain, %d with err > 1e-6; %s" % (lo, hi if hi < 1e8 else 0, len(b), big, dict(c)))
band = [r for r in rows if 253.0 <= f(r["D"]) <= 260.0]
print("\nband D 253-260: %d rows; err > 1e-6: %d; max err %.2g at D %s" % (len(band), sum(f(r["err"]) > 1e-6 for r in band), max(f(r["err"]) for r in band), max(band, key=lambda r: f(r["err"]))["D"][:9]))
print("  by err_kind:", dict(collections.Counter(r["err_kind"] for r in band)))
print("  by source  :", dict(collections.Counter(r["source"].split(":")[0] for r in band)))
print("  the one non-chain_fit row:", [(r["D"][:8], r["kind"], r["err"], r["err_kind"], r["source"]) for r in band if r["kind"] != "chain_fit"])
D = np.array([f(r["D"]) for r in band if r["kind"] == "chain_fit"]); E = np.array([f(r["err"]) for r in band if r["kind"] == "chain_fit"])
print("  chain_fit rows: D %.4f..%.4f; err at D<255: %.1e..%.1e; 257-258.5: %.1e..%.1e; >259.5: %.1e..%.1e" % (D.min(), D.max(), E[D < 255].min(), E[D < 255].max(), E[(D > 257) & (D < 258.5)].min(), E[(D > 257) & (D < 258.5)].max(), E[D > 259.5].min(), E[D > 259.5].max()))
piv = {}
for r in csv.DictReader(open(sys.argv[2])):
    if r["order"] == "130": piv[round(float(r["D"]), 6)] = float(r["pivot_min"])
v = []
for r in wp:
    p = piv.get(round(f(r["D"]), 6))
    if p: v.append(f(r["err"]) * p)
v = np.array(v)
print("\nweak pivot rows with a stored pivot: %d of %d; err * p_min: min %.3e max %.3e (rule: K = 4.4e-37, err printed to 2 digits)" % (len(v), len(wp), v.min(), v.max()))
print("  rows where err*p_min differs from 4.4e-37 by > 3%%: %d" % int((np.abs(v / 4.4e-37 - 1) > 0.03).sum()))
