#!/usr/bin/env python3
"""The planted control: a trimmed centre JSON of M5_a whose Dg has its outer block replaced so that S = TARGET (exactly, then
rounded to float64 as a stored Dg would be). plan_planted.py runs the real `plan` on it.
    mk_planted.py CENTRE.json OUT.json"""
import json
import sys

import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 300
TARGET = np.array([[-0.25, -0.05], [0.20, -0.35]])
d = json.load(open(sys.argv[1]))
rec = d["history"][-1]
M = d["M"]
o, H = [0, 1], list(range(2, M + 1))
Df = [[arb(float(arb(x).mid())) for x in r] for r in rec["Dg"]]
blk = lambda r, c: arb_mat([[Df[i][j] for j in c] for i in r])
base = blk(o, H) * blk(H, H).inv() * blk(H, o)
new = [[arb(float((arb(float(TARGET[i, j])) + base[i, j]).mid())) for j in o] for i in o]
for i in o:
    for j in o:
        Df[i][j] = new[i][j]
rec2 = {k: rec[k] for k in ("it", "mode", "p_in", "g", "full_step")}
rec2["Dg"] = [[repr(float(x.mid())) for x in r] for r in Df]
json.dump({"M": M, "history": [rec2]}, open(sys.argv[2], "w"))
print("target singular values", np.linalg.svd(TARGET, compute_uv=False))
