"""The worst midpoint ratio of review_M2_d2mid.py at M = 5 under several ways of forming Y FD = Yn D2c (the issue #1304
diagnosis). Usage: variants.py BOX FD (run from solver/proof)."""
import json
import math
import os
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.getcwd())
src = open("review_M2_d2mid.py").read()
exec(src[:src.index("def exact_matvec")] if "def exact_matvec" in src else src[:src.index("bx = json.load")])  # imports, jump_rows_M, assemble_M
from flint import arb, arb_mat, ctx  # noqa: E402

t0 = time.time()
bx = json.load(open(sys.argv[1]))
M = bx["M"]
m = M + 1
fd = json.load(open(sys.argv[2]))
Y, G1, G2, ell, LV0 = assemble_M(bx)
print(f"assembly {time.time() - t0:.1f} s")
D2 = np.array(fd["D2"])
err = np.nan_to_num(np.array(fd["err"]), nan=0.0)
G = [[float(arb(x).mid()) for x in r] for r in bx["Gamma"]]
D1 = np.array([[float(LV0[i][j].mid()) for j in range(m)] for i in range(m)])
D2c = D2.copy()
for j in range(2):
    for k in range(2):
        for i in range(2, m):
            D2c[:, j, k] += D1[:, i] * G[i - 2][j + k]
Yn = np.array([[float(Y[i, j].mid()) for j in range(m)] for i in range(m)])
pairs = [(j, k) for j in range(m) for k in range(j, m)]


def seq(a, b):
    s = 0.0
    for x, y in zip(a, b):
        s += x * y
    return s


def seq_fma(a, b):
    s = 0.0
    for x, y in zip(a, b):
        s = math.fma(x, y, s)
    return s


def pair2(a, b):
    p = [x * y for x, y in zip(a, b)]
    while len(p) > 1:
        p = [p[i] + p[i + 1] if i + 1 < len(p) else p[i] for i in range(0, len(p), 2)]
    return p[0]


def exact(a, b):
    return float(sum((Fraction(x) * Fraction(y) for x, y in zip(a, b)), Fraction(0)))


def arb_yn(a, b):
    ctx.prec = 768
    return float(sum((arb(x) * arb(y) for x, y in zip(a, b)), arb(0)).mid())


def acc2(a, b):           # two accumulators (even, odd), then added
    s0 = s1 = 0.0
    for q, (x, y) in enumerate(zip(a, b)):
        if q % 2:
            s1 += x * y
        else:
            s0 += x * y
    return s0 + s1


def acc2_fma(a, b):
    s0 = s1 = 0.0
    for q, (x, y) in enumerate(zip(a, b)):
        if q % 2:
            s1 = math.fma(x, y, s1)
        else:
            s0 = math.fma(x, y, s0)
    return s0 + s1


def acc4_fma(a, b):
    s = [0.0] * 4
    for q, (x, y) in enumerate(zip(a, b)):
        s[q % 4] = math.fma(x, y, s[q % 4])
    return (s[0] + s[1]) + (s[2] + s[3])


def acc4(a, b):
    s = [0.0] * 4
    for q, (x, y) in enumerate(zip(a, b)):
        s[q % 4] += x * y
    return (s[0] + s[1]) + (s[2] + s[3])


def mk(f):
    return lambda col: np.array([f(list(Yn[i]), list(col)) for i in range(m)])


variants = {
    "numpy @ (this machine's BLAS)": lambda col: Yn @ col,
    "np.dot": lambda col: np.dot(Yn, col),
    "einsum": lambda col: np.einsum("ij,j->i", Yn, col),
    "sequential": mk(seq),
    "sequential, reversed": lambda col: np.array([seq(list(Yn[i])[::-1], list(col)[::-1]) for i in range(m)]),
    "sequential fma": mk(seq_fma),
    "pairwise": mk(pair2),
    "2 accumulators": mk(acc2),
    "2 accumulators fma": mk(acc2_fma),
    "4 accumulators": mk(acc4),
    "4 accumulators fma": mk(acc4_fma),
    "exact, rounded once (Fraction)": mk(exact),
    "arb 768 of Yn, rounded once": mk(arb_yn),
}
try:
    import la
    variants["la.matmul (detla)"] = lambda col: la.matmul(Yn, col)
except Exception as e:  # noqa: BLE001
    print("la unavailable:", e)


def yexact(col):          # Y at 768 bits (the M >= 7 form), not rounded to float64
    ctx.prec = 768
    v = Y * arb_mat([[arb(x)] for x in col])
    return np.array([float(v[i, 0].mid()) for i in range(m)])


variants["arb 768 of Y (unrounded), as at M >= 7"] = yexact

yerr_ref = {(j, k): np.array([exact(list(np.fabs(Yn[i])), list(err[:, j, k])) for i in range(m)]) for (j, k) in pairs}
yerr_blas = {(j, k): np.abs(Yn) @ err[:, j, k] for (j, k) in pairs}
print("yerr: entries where the BLAS differs from the exact rounding:",
      sum(int(np.sum(yerr_ref[p] != yerr_blas[p])) for p in pairs), "of", m * len(pairs))
ref = None
for name, f in variants.items():
    worst, arg = 0.0, None
    vals = {}
    for p, (j, k) in enumerate(pairs):
        yfd = f(D2c[:, j, k])
        vals[(j, k)] = yfd
        yerr = yerr_ref[(j, k)]
        for i in range(m):
            z = G2[i][p]
            mid = float(z.mid())
            r = abs(yfd[i] - mid) / (3 * yerr[i] + 1e-10 * abs(yfd[i]) + 1e-300)
            if r > worst:
                worst, arg = r, (i, j, k, yfd[i], mid)
    if ref is None:
        ref = vals
    ndiff = sum(int(np.sum(vals[p] != ref[p])) for p in pairs)
    print(f"{name:42s} worst {worst!r:24s} at (i, j, k) = {arg[:3]}, Y FD {arg[3]!r}, mid {arg[4]!r}; entries != BLAS: {ndiff}")

# bit-for-bit comparison of the three once-rounded forms, and yerr in arb against Fraction
fe, fa, fl = mk(exact), mk(arb_yn), variants.get("la.matmul (detla)")
neq = sum(int(np.sum(fe(D2c[:, j, k]) != fa(D2c[:, j, k]))) + (int(np.sum(fe(D2c[:, j, k]) != fl(D2c[:, j, k]))) if fl else 0) for (j, k) in pairs)
nerr = sum(int(np.sum(yerr_ref[(j, k)] != mk(arb_yn)(D2c[:, j, k]) * 0 + np.array([arb_yn(list(np.fabs(Yn[i])), list(err[:, j, k])) for i in range(m)]))) for (j, k) in pairs)
print("Y FD: entries where Fraction, arb and la.matmul differ:", neq, "; yerr: entries where arb differs from Fraction:", nerr)
import certify_M2 as C
ok, worst, wrel, wmid = C.d2check(bx, sys.argv[2], verbose=False)
print("certify_M2.d2check: ok", ok, "worst", repr(worst), "worst midpoint ratio", repr(wmid))
A = C.assemble(bx)
Ync = np.array([[float(A["Y"][i, j].mid()) for j in range(m)] for i in range(m)])
print("d2check's Yn == the review's Yn:", bool(np.all(Ync == Yn)), "; max |Y - Y'| / |Y|:", float(np.max(np.abs(Ync - Yn)) / np.max(np.abs(Yn))))

# the stored log's 0.01569136142996235 from the same inputs: the Y FD value at the worst entry that gives it
p = pairs.index((1, 5))
mid = float(G2[1][p].mid())
ye = yerr_ref[(1, 5)][1]
for y in (-544989133854.0, -544989133854.125, -544989133854.25, fe(D2c[:, 1, 5])[1]):
    print(f"Y FD at (1, 1, 5) = {y!r}: ratio {abs(y - mid) / (3 * ye + 1e-10 * abs(y) + 1e-300)!r}")
t = [Yn[1, q] * D2c[q, 1, 5] for q in range(m)]
print("its six terms:", [f"{x:.4e}" for x in t], "; the largest's ulp", math.ulp(max(abs(x) for x in t)))
