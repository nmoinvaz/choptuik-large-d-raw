#!/usr/bin/env python3
"""Independent reference for `certify_M2_fd.py structure`: python fractions only (exact rational arithmetic).
No flint, no numpy, no la.py. It shares with the code under test the three input files (centre record, fd file, chart file) and
the print format, which is copied here as text.

    python3 ref_structure.py M CENTRE FD [CHART] [--mode=exact|rounded] [--ulp=I,J] [--dump=FILE]

D1 = the correctly rounded float64 of the exact product Dg T (Dg: the mid of each ball string, correctly rounded to float64).
The chart step is IEEE float64 elementwise, as in the code (Python floats are IEEE doubles; no fused multiply-add).
  exact:   YD2 = D1^-1 D2 exactly (Fractions), each entry rounded once to float64.
  rounded: Y = D1^-1 rounded entrywise to float64, then YD2 = Y D2 with each entry the correctly rounded exact dot product
           (what la.inv followed by la.matmul give).
--ulp=I,J moves D1[I][J] by one ulp up before the inverse (the mutation of the reference).
--dump=FILE writes YD2 as hex floats, one line per entry, for a bit-level comparison.
"""
import json
import math
import sys
from fractions import Fraction


def mid_of(s):
    """exact value of the mid of "[mid +/- rad]" (or of a plain decimal)"""
    s = str(s).strip()
    if s.startswith("["):
        s = s[1:].split("+/-")[0].strip()
    return Fraction(s)


def to_f(q):
    return float(q)                     # int / int true division: correctly rounded


def inverse(A):
    n = len(A)
    W = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(W[r][c]))
        if W[p][c] == 0:
            raise ZeroDivisionError("singular")
        W[c], W[p] = W[p], W[c]
        d = W[c][c]
        W[c] = [x / d for x in W[c]]
        for r in range(n):
            if r != c and W[r][c] != 0:
                f = W[r][c]
                W[r] = [x - f * y for x, y in zip(W[r], W[c])]
    return [row[n:] for row in W]


def structure(M, centre_file, fdfile, chart_file=None, mode="exact", ulp=None):
    m = M + 1
    fd = json.load(open(fdfile))
    D2 = [[[float(x) for x in b] for b in a] for a in fd["D2"]]
    T = [[float(x) for x in r] for r in fd["T"]]
    rec = json.load(open(centre_file))
    Dgq = [[mid_of(x) for x in r] for r in (rec["history"][-1]["Dg"] if "history" in rec else rec["Dg"])]
    Dg = [[to_f(x) for x in r] for r in Dgq]
    D1 = [[to_f(sum(Fraction(Dg[i][k]) * Fraction(T[k][j]) for k in range(m))) for j in range(m)] for i in range(m)]
    if ulp:
        i, j = ulp
        D1[i][j] = math.nextafter(D1[i][j], math.inf)
    if chart_file:
        G = [[float(x) for x in r] for r in json.load(open(chart_file))["Gamma"]]
        for j in range(2):
            for k in range(2):
                for i in range(2, m):
                    for a in range(m):
                        D2[a][j][k] += D1[a][i] * G[i - 2][j + k]
    Y = inverse(D1)
    if mode == "rounded":
        Y = [[Fraction(to_f(x)) for x in r] for r in Y]
    YD2 = [[[to_f(sum(Y[i][a] * Fraction(D2[a][j][k]) for a in range(m))) for k in range(m)] for j in range(m)]
           for i in range(m)]
    blocks = {"o": [0, 1]}
    for nu in range(3, M + 1, 2):
        blocks[f"z{nu}"] = [2 + (nu - 3), 3 + (nu - 3)]
    names = list(blocks)

    def mx(rows, js, ks):
        return max(abs(YD2[i][j][k]) for i in rows for j in js for k in ks)

    out = []
    out.append(f"M = {M}: max |Y D^2 gt| per (row block, pair block) at 0 ({'second' if chart_file else 'first'}-order chart)")
    out.append("   rows / pairs  " + "  ".join(f"{a + b:>9s}" for ai, a in enumerate(names) for b in names[ai:]))
    for r in names:
        vals = [mx(blocks[r], blocks[a], blocks[b]) for ai, a in enumerate(names) for b in names[ai:]]
        out.append(f"   {r:13s} " + "  ".join(f"{v:9.2e}" for v in vals))
    oo = mx([0, 1], [0, 1], [0, 1])
    zoz = 0.0
    for z in names[1:]:
        for zz in names[1:]:
            zoz = max(zoz, mx(blocks[z], [0, 1], blocks[zz]))
    out.append(f"   outer rows: h < 1/|Y D^2|_(o,oo) = {1 / oo:.2e}; inner rows: h < 1/(2 max |Y D^2|_(z,oz)) = "
               f"{(1 / (2 * zoz)) if zoz else float('inf'):.2e}")
    for zz in names[1:]:
        a = mx([0, 1], [0, 1], blocks[zz])
        b = max(mx(blocks[z], blocks[zz], blocks[zz]) for z in names[1:])
        out.append(f"   inner width {zz}: w < 1/(2 |Y D^2|_(o,o{zz})) = {1 / (2 * a):.2e} and < 1/|Y D^2|_(z,{zz}{zz}) = "
                   f"{1 / b:.2e}")
    return out, YD2


if __name__ == "__main__":
    argv = sys.argv[1:]
    opts = {a.split("=", 1)[0][2:]: a.split("=", 1)[1] for a in argv if a.startswith("--")}
    pos = [a for a in argv if not a.startswith("--")]
    M, centre, fdf = int(pos[0]), pos[1], pos[2]
    chart = pos[3] if len(pos) > 3 else None
    ulp = tuple(int(x) for x in opts["ulp"].split(",")) if "ulp" in opts else None
    lines, YD2 = structure(M, centre, fdf, chart, opts.get("mode", "exact"), ulp)
    print("\n".join(lines))
    if "dump" in opts:
        with open(opts["dump"], "w") as fh:
            for i, a in enumerate(YD2):
                for j, b in enumerate(a):
                    for k, v in enumerate(b):
                        fh.write(f"{i} {j} {k} {v.hex()}\n")
