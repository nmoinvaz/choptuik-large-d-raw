"""#1220 follow-up (loop2): the prediction of (direct - chain row) at the 25 chain_fit D below 216, written before the runs.
python predict_loop2.py DELTA_ALL_OLD DELTA_ALL_NOW SUMMARY_TSV D_LIST OUT_CSV
DELTA_ALL_OLD: hp/data/delta_all.csv before the 118 loop solves entered (main 191bf113: chain_fit rows at the integer D);
DELTA_ALL_NOW: hp/data/delta_all.csv with the 25 rows (main ba27c49e); SUMMARY_TSV: I1220-win2/loop/grade/summary.tsv (the loop's Delta per integer D);
D_LIST: loop2/d_list.txt. The direct solves minus the old chain rows at the integer D 150 to 215 are smooth in D (the table's d6 fit error);
a quintic in (D - 182.5)/32.5 over them is evaluated at each of the 25 D. OUT_CSV: D, row Delta, row err, predicted direct - row, predicted share of err."""
import csv
import sys
from decimal import Decimal, getcontext

import numpy as np

getcontext().prec = 60
old_p, now_p, sum_p, dl_p, out_p = sys.argv[1:6]
old = {r["D"]: r for r in csv.DictReader(open(old_p, encoding="utf8"))}
now = {r["D"]: r for r in csv.DictReader(open(now_p, encoding="utf8"))}
pts = []
for line in open(sum_p):
    p = line.rstrip("\n").split("\t")
    if len(p) >= 4 and p[0][0].isdigit() and float(p[0]) >= 150 and p[0] in old and old[p[0]]["kind"] == "chain_fit":
        pts.append((float(p[0]), float(Decimal(p[1].split()[0]) - Decimal(old[p[0]]["Delta"]))))
pts.sort()
x = np.array([q[0] for q in pts])
y = np.array([q[1] for q in pts])
t = (x - 182.5) / 32.5
c = np.polyfit(t, y, 5)
print(f"{len(pts)} integer D from {x[0]:g} to {x[-1]:g}; quintic max residual {abs(y - np.polyval(c, t)).max():.2e}")
with open(out_p, "w", newline="\n") as f:
    f.write("D,row_Delta,row_err,pred_direct_minus_row,pred_share_of_err\n")
    for d in open(dl_p).read().split():
        r = now[d]
        assert r["kind"] == "chain_fit", d
        pv = float(np.polyval(c, (float(d) - 182.5) / 32.5))
        f.write(f"{d},{r['Delta']},{r['err']},{pv:.4e},{pv / float(r['err']):+.4f}\n")
