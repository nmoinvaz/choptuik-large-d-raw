#!/usr/bin/env python3
"""The Schur complement S of certify_M.py's plan(), computed exactly (arb, 300 bits) from the stored Dg of history[-1].
    plan_exact.py FILE.json            S from (i) the stored 20-digit strings and (ii) the float64 matrix plan() uses, against plan()'s path
    plan_exact.py --planted FILE.json  control: Doo replaced so that S equals a chosen matrix; the exact path must return it
Needs numpy and python-flint."""
import json
import sys

import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 300
planted = sys.argv[1] == "--planted"
d = json.load(open(sys.argv[-1]))
M = d["M"]
rec = d["history"][-1]
o, H = [0, 1], list(range(2, M + 1))
Dstr = [[arb(x) for x in r] for r in rec["Dg"]]                       # the stored 20-digit strings, as balls
Df = np.array([[float(x.mid()) for x in r] for r in Dstr])            # what plan() sees


def blocks(rows):
    return (arb_mat([[rows[i][j] for j in c] for i in r]) for r, c in ((o, o), (o, H), (H, o), (H, H)))


def schur(rows):
    Doo, DoH, DHo, DHH = blocks(rows)
    return Doo - DoH * DHH.inv() * DHo, (Doo, DoH, DHo, DHH)


def sv(S):
    return np.linalg.svd(np.array([[float(S[i, j].mid()) for j in range(2)] for i in range(2)]), compute_uv=False)


def float_path(Dm):
    DHH, DHo, DoH, Doo = Dm[np.ix_(H, H)], Dm[np.ix_(H, o)], Dm[np.ix_(o, H)], Dm[np.ix_(o, o)]
    L = DoH @ np.linalg.inv(DHH)
    return np.linalg.svd(Doo - L @ DHo, compute_uv=False)


if planted:
    target = np.array([[-0.25, -0.05], [0.20, -0.35]])                # chosen S, singular values known
    rows = [[arb(float(Df[i, j])) for j in range(M + 1)] for i in range(M + 1)]
    _, (Doo, DoH, DHo, DHH) = schur(rows)
    base = DoH * DHH.inv() * DHo
    new_oo = arb_mat([[arb(float(target[i, j])) + base[i, j] for j in range(2)] for i in range(2)])
    for i in o:
        for j in o:
            rows[i][j] = arb(float(new_oo[i, j].mid()))               # Doo' rounded to float64, as a stored Dg would be
    S, _ = schur(rows)
    Dp = np.array([[float(x.mid()) for x in r] for r in rows])
    print("planted target singular values:", np.linalg.svd(target, compute_uv=False))
    print("exact path on the planted matrix:", sv(S))
    print("float64 path on the planted matrix:", float_path(Dp))
    sys.exit(0)

S1, _ = schur(Dstr)
S2, _ = schur([[arb(float(Df[i, j])) for j in range(M + 1)] for i in range(M + 1)])
print("M", M, "history[-1] it", rec["it"])
print("exact S from the stored 20-digit strings  sv:", sv(S1), " ball radius max %.1e" % max(float(S1[i, j].rad()) for i in range(2) for j in range(2)))
print("exact S from the float64 matrix           sv:", sv(S2), " ball radius max %.1e" % max(float(S2[i, j].rad()) for i in range(2) for j in range(2)))
print("float64 path of plan()                    sv:", float_path(Df))
