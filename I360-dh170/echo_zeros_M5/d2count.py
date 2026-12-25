import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import certify_M2 as C2, la
from flint import arb
bx = json.load(open(sys.argv[1])); fdf = sys.argv[2]
M = bx["M"]; m = M + 1
A = C2.assemble(bx); fd = json.load(open(fdf))
D2 = np.array(fd["D2"]); err = np.nan_to_num(np.array(fd["err"]), nan=0.0)
G = [[float(arb(x).mid()) for x in r] for r in bx["Gamma"]]
D1 = np.array([[float(A["LV0"][i, j].mid()) for j in range(m)] for i in range(m)])
D2c = D2.copy()
for j in range(2):
    for k in range(2):
        for i in range(2, m):
            D2c[:, j, k] += D1[:, i] * G[i - 2][j + k]
Yn = np.array([[float(A["Y"][i, j].mid()) for j in range(m)] for i in range(m)])
rows = []
for p, (j, k) in enumerate(C2.C2.pair_list(m)):
    yfd = la.matmul(Yn, D2c[:, j, k]); yerr = la.matmul(np.fabs(Yn), err[:, j, k])
    for i in range(m):
        z = A["G2"][i][p]; mid = float(z.mid()); rad = float(z.rad())
        dev = abs(yfd[i] - mid); tol = 3 * yerr[i] + 1e-10 * abs(yfd[i]) + 1e-300
        rows.append((dev / tol, i, j, k, yfd[i], mid, rad, yerr[i], dev))
rows.sort(reverse=True)
print("ratio i j k  FD  mid  rad  yerr  dev   dev/|FD| yerr/|FD|  rad/|FD|")
for r in []:
    print("%.2e %d %d %d %+.6e %+.6e %.1e %.1e %.1e  %.1e %.1e %.1e" % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[8]/abs(r[4]), r[7]/abs(r[4]), r[6]/abs(r[4])))
n = len(rows); print("entries", n, "ratio>1:", sum(r[0] > 1 for r in rows), " scale: max|FD|", max(abs(r[4]) for r in rows))
from collections import Counter
bad = [r for r in rows if r[0] > 1]
print("failing (ratio>1):", len(bad), "of", n)
print("by (j,k):", sorted(Counter((r[2], r[3]) for r in bad).items()))
print("by max(j,k):", sorted(Counter(max(r[2], r[3]) for r in bad).items()))
print("by i:", sorted(Counter(r[1] for r in bad).items()))
