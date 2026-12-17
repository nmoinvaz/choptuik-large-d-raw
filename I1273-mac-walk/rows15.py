"""The rows of TABLE at the D of table59.csv on D <= 3.02 (bar.md's 15 rows), as a table for bar_check.py.

    python3 rows15.py table59.csv TABLE > table15_new.csv
"""
import csv, sys
d59 = {r["D"] for r in csv.DictReader(open(sys.argv[1]))}
rows = list(csv.DictReader(open(sys.argv[2])))
w = csv.DictWriter(sys.stdout, rows[0].keys(), lineterminator="\n")
w.writeheader()
w.writerows(r for r in rows if r["D"] in d59 and float(r["D"]) <= 3.02 + 1e-12)
