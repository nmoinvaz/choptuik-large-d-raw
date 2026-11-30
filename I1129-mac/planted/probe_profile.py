"""#1129 measurement 3, diagnostic: band 1's term profile log10(T_U(j)/V_U) and its own coefficients' growth
log10 max_theta |b_j| per order, from a series file. Usage: probe_profile.py AMPL.npz [STEP]"""
import sys
import math
import numpy as np
import band1_family as bf
from flint import fmpq

path = sys.argv[1]
step = int(sys.argv[2]) if len(sys.argv) > 2 else 10
r = np.load(path)
a, D = float(r["a"]), float(r["D"])
N = int(round((D - 2) / 2))
K = min(int(r["K"]), r["U"].shape[0] - 1)
J = K - N
Y = {f: r[f] for f in bf.FIELDS}
rows = list(range(N, N + J + 1))
Pfix = bf.pfix_for(Y, rows, int(r["dps"]))
Yr = bf.fix_all(Y, rows, Pfix, 0)
Yi = {f: {N + i: Yr[f][i] for i in range(J + 1)} for f in bf.OUTF}
fa = bf.frac_a(a)
tJ = fmpq((1 / (2 + fa)).numerator, (1 / (2 + fa)).denominator)
lscale = -Pfix * bf.L2 - N * math.log10(1 + a)
B, A = bf.split(Yi, N, J)
f = "U"
th = len(B[f])
lb = [max(bf.lg_int(B[f][t][j]) for t in range(th)) + lscale for j in range(J + 1)]
lt = bf.lg_q(tJ)
lV = max(bf.lg_q(np.sum([0]) + 0 if False else __import__("flint").fmpz_poly(B[f][t][: J + 1])(tJ)) for t in range(th)) + lscale
print(f"{path}: D {D}, N {N}, a {a}, J {J}, field U, log10 V {lV:.2f}")
print("j, log10 max|b_j|, its rate over the previous STEP orders, log10 T(j)/V")
for j in range(0, J + 1, step):
    rate = (lb[j] - lb[j - step]) / step if j >= step else float("nan")
    print(j, round(lb[j], 2), round(rate, 3), round(lb[j] + j * lt - lV, 2))
