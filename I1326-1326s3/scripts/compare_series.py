"""The rows of hp/data/points_1326s3.csv against the series' values at the same D. compare_series.py ROWS.csv SERIES.csv
(SERIES: hp/data/points_series_low.csv of wip/i1326-low-cone)"""
import csv, sys
from decimal import Decimal
rows = {Decimal(r["D"]): r for r in csv.DictReader(open(sys.argv[1]))}
series = {Decimal(r["D"]): r for r in csv.DictReader(open(sys.argv[2])) if r["solution"] == "3"}
print("D | points | kf | grid minus series | row's error | series' error")
for D in sorted(set(rows) & set(series), reverse=True):
    a, b = rows[D], series[D]
    print(f"{D} | {a['M']} | {a['kf']} | {float(Decimal(a['Delta']) - Decimal(b['Delta'])):+.1e} | {a['error']} | {b['error']}")
print("48 points or more, no series value at that D:", " ".join(str(D) for D in sorted(set(rows) - set(series), reverse=True) if int(rows[D]["M"]) >= 48))
