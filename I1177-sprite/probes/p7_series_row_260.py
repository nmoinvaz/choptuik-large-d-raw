"""P7: track C's series row at D 260.0 of delta_all.csv against the degree-7 interpolant of the ladder fit's predictions
(the one p3 uses). Usage: p7_series_row_260.py delta_all.csv chain_vs_ladder.csv"""
import csv, sys
import numpy as np
from mpmath import mp, mpf
mp.dps = 40
rows = list(csv.DictReader(open(sys.argv[1])))
ser = [r for r in rows if r["kind"] == "series"]
print("series rows:", [(r["D"][:7], r["err"]) for r in ser])
pts = sorted((float(r["D"]), float(r["Delta_pred"])) for r in csv.DictReader(open(sys.argv[2])) if r["chain"] == "ks_chain3b")
D = np.array([a for a, _ in pts]); Y = np.array([b for _, b in pts]); t = lambda x: (np.asarray(x) - 257.0) / 8.0
f = np.polynomial.chebyshev.Chebyshev.fit(t(D), Y, 7)
for r in ser:
    d = float(r["D"])
    if d <= 263.0:
        print("D %.4f series Delta %s  err %s  ladder interpolant %.15f  diff %+.3e  (interpolant LOO 1e-13)" % (
            d, r["Delta"][:20], r["err"], f(t(d)), float(mpf(r["Delta"])) - f(t(d))))
