"""x2 by M: zeros.csv rows for M = 3 and 5, then any M = 7 rows given as JSON files
{"A":..,"w":..,"p":[A,w,B3,C3,B5,C5,B7,C7],"method":..,"source":..}.  usage: make_csv.py zeros.csv out.csv [m7.json ...]"""
import csv
import json
import sys
from math import hypot

rows = list(csv.DictReader(open(sys.argv[1])))
pick = lambda M: next(r for r in rows if r["zero"] == "x2" and r["M"] == str(M))
recs = []
for M, method in ((3, "certified zero, Theorem A(M = 3) box"), (5, "hier_nb.py walk, iteration 7")):
    r = pick(M)
    p = [r["A"], r["wf"]] + [r[f"{c}{n}"] for n in range(3, M + 1, 2) for c in "BC"]
    recs.append({"A": r["A"], "w": r["wf"], "p": p, "method": method, "source": "hp/i1080/zeros.csv"})
for f in sys.argv[3:]:
    recs.append(json.load(open(f)))
out, prev = [], None
for d in recs:
    p = [float(x) for x in d["p"]]
    M = len(p) - 1
    F = [p[0]] + [hypot(p[k], p[k + 1]) for k in range(2, M + 1, 2)]
    out.append({"zero": "x2", "M": M, "A": f"{float(d['A']):.9f}", "w_over_winf": f"{float(d['w']):.9f}",
                "F3_over_F1": f"{F[1] / F[0]:.4f}", "F5_over_F3": f"{F[2] / F[1]:.4f}" if len(F) > 2 else "",
                "F7_over_F5": f"{F[3] / F[2]:.4f}" if len(F) > 3 else "",
                "shift_from_M_minus_2": f"{hypot(float(d['A']) - prev[0], float(d['w']) - prev[1]):.4f}" if prev else "",
                "method": d["method"], "source": d["source"]})
    prev = (float(d["A"]), float(d["w"]))
with open(sys.argv[2], "w") as fh:
    w = csv.DictWriter(fh, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(open(sys.argv[2]).read())
