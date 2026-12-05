"""replaced_check.py SERIES.csv REPLACED.csv: the series rows of delta_replaced.csv against delta_series.csv's "row" rows, as hp/jump.py
series_check defines it (jump.py needs hpkernel here): the Delta (the two stored parts, as dd_parts.total) and E (the err column) must equal
the series file's for every series row held. Exit 1 on any difference."""
import csv
import sys

sys.path.insert(0, "/home/sprite/w1229/hp")
import mpmath as mp  # noqa: E402
import dd_parts  # noqa: E402

mp.mp.dps = 40
ser = {r["D"]: r for r in csv.DictReader(open(sys.argv[1])) if r["use"] == "row"}
rep = [r for r in csv.DictReader(open(sys.argv[2])) if r["kind"] == "series"]
bad = 0
for r in rep:
    s = ser[r["D"]]
    dv = dd_parts.total(r, dd_parts.DD) - dd_parts.total(s, dd_parts.DD)
    if dv != 0 or r["err"] != s["E"]:
        bad += 1
print(f"{len(rep)} series rows in {sys.argv[2].split('/')[-1]}; {len(rep) - bad} equal the series file's value and E; {bad} differ")
sys.exit(1 if bad else 0)
