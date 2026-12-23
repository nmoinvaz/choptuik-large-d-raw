"""zero estimate: Newton in (A, w) on r1 with J = Dg_oo + Dg_oH C from a m7_zero_mp.py record (first history entry),
applied to r1 of a tune record.  usage: predict.py n1.json tune.json"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60
val = lambda x: mp.mpf(x.strip("[]").split("+/-")[0].strip() or 0)
h = json.load(open(sys.argv[1]))["history"][0]
Dg = mp.matrix([[val(x) for x in r] for r in h["Dg"]])
m = Dg.rows
H = list(range(2, m))
DHH = mp.matrix([[Dg[i, j] for j in H] for i in H])
J = mp.matrix([[Dg[i, j] for j in (0, 1)] for i in (0, 1)])
for c in (0, 1):
    col = -mp.lu_solve(DHH, mp.matrix([Dg[i, c] for i in H]))
    for i in (0, 1):
        J[i, c] += sum(Dg[i, H[k]] * col[k] for k in range(len(H)))
d = json.load(open(sys.argv[2]))
r = mp.matrix([val(x) for x in d["r1"]])
x = -mp.lu_solve(J, r)
A, w = mp.mpf(d["A"]), mp.mpf(d["w"])
print(f"from A {mp.nstr(A, 8)} w {mp.nstr(w, 8)}, H step {d['H_step']:.1e}: correction dA {mp.nstr(x[0], 4)}, "
      f"dw {mp.nstr(x[1], 4)} -> A {mp.nstr(A + x[0], 7)}, w {mp.nstr(w + x[1], 7)}")
