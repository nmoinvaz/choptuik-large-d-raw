import csv
import sys
from decimal import Decimal, getcontext

getcontext().prec = 40
rows = list(csv.DictReader(open(sys.argv[1])))
last = {}
for r in rows:
    folder = r["state"].split("/")[0]
    if folder:
        last[folder, r["D"]] = r
for side in ("fifth_kf11", "fifth_M48", "fourth_kf9", "fourth_M48", "fourth_M64"):
    base = "fifth_kf9" if side.startswith("fifth") else "fourth_q9"
    for (folder, D), r in sorted(last.items(), key=lambda x: (x[0][0], float(x[0][1]))):
        if folder == side and (base, D) in last:
            b = last[base, D]
            print(f"{side} D {D}: M {r['M']} kf {r['kf']} minus {base} M {b['M']} kf {b['kf']}: "
                  f"Delta {Decimal(r['Delta']) - Decimal(b['Delta']):.3E}, last stage change {r['change']}")
