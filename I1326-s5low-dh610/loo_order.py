"""loo_order.py: leave-one-out miss of each low-D row of points_series_s5low.csv, in x = 1/(D-2), with the 4 and the 6 nearest other rows (cubic and quintic), through la.polyfit; --mutate=row adds 3e-6 to the row first"""
import csv, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5low/solver/proof")
import numpy as np, la
mut = "--mutate=row" in sys.argv
rows = sorted((1 / (float(r["D"]) - 2), float(r["Delta"])) for r in csv.DictReader(open("/home/nathan/Source/choptuik-1326s5low/hp/data/points_series_s5low.csv")) if float(r["D"]) <= 17)
if mut: rows[len(rows) // 2] = (rows[len(rows) // 2][0], rows[len(rows) // 2][1] + 3e-6)
print("D        cubic(4 nearest)   quintic(6 nearest)")
for i, (x, y) in enumerate(rows):
    o = sorted((r for j, r in enumerate(rows) if j != i), key=lambda r: abs(r[0] - x))
    out = []
    for n in (4, 6):
        p = o[:n]; c = la.polyfit([a - x for a, b in p], [b for a, b in p], n - 1)
        out.append(c[-1] - y)
    print(f"{1 / x + 2:7.4g}  {out[0]:+.2e}        {out[1]:+.2e}")
