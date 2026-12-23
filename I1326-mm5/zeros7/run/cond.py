"""Condition number (2-norm, 60 digits) of the full 8x8 Jacobian Dg in an m7_zero_mp.py run record, at its zero."""
import json, sys
from mpmath import mp, matrix, mpf, svd_r
mp.dps = 60
for f in sys.argv[1:]:
    d = json.load(open(f))
    h = d["history"][d["zero_it"]]
    J = matrix([[mpf(x.strip("[]").split(" +/- ")[0]) for x in r] for r in h["Dg"]])
    E = J.copy()
    for i in range(E.rows):
        m = max(abs(E[i, j]) for j in range(E.cols))
        for j in range(E.cols):
            E[i, j] /= m
    c = [max(s) / min(s) for s in (list(svd_r(M, compute_uv=False)) for M in (J, E))]
    print(f"{f}: 8x8, cond {mp.nstr(c[0], 3)}, rows scaled to unit max {mp.nstr(c[1], 3)}")
