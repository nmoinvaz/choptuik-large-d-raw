"""how many digits of Dg the chart's tilt C needs at M = 9: C from Dg rounded to n digits, against C from all 60"""
import json
import sys

sys.path.insert(0, ".")
from flint import arb, ctx

import certify_M as CM

rec = json.load(open(sys.argv[1]))
ctx.prec = CM.KPREC
full = [[arb(arb(x).mid()) for x in r] for r in rec["history"][-1]["Dg"]]
C = CM.tilt_from(full, 9)
for n in (20, 30, 40, 50):
    ctx.prec = CM.KPREC
    cut = [[arb(arb(x.str(n, radius=False)).mid()) for x in r] for r in full]
    Cn = CM.tilt_from(cut, 9)
    ctx.prec = CM.KPREC
    worst = max(float(abs((Cn[i][j] - C[i][j]) / C[i][j]).mid()) for i in range(len(C)) for j in range(len(C[0])))
    print(f"Dg to {n} digits: largest relative error of C {worst:.1e}")
