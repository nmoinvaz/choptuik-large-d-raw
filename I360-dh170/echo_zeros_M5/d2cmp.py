import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import certify_M2 as C2, la
from flint import arb
bx = json.load(open(sys.argv[1])); files = sys.argv[2:]
M = bx["M"]; m = M + 1
A = C2.assemble(bx)
G = [[float(arb(x).mid()) for x in r] for r in bx["Gamma"]]
D1 = np.array([[float(A["LV0"][i, j].mid()) for j in range(m)] for i in range(m)])
Yn = np.array([[float(A["Y"][i, j].mid()) for j in range(m)] for i in range(m)])
out = []
for f in files:
    fd = json.load(open(f)); D2c = np.array(fd["D2"]); err = np.nan_to_num(np.array(fd["err"]), nan=0.0)
    for j in range(2):
        for k in range(2):
            for i in range(2, m):
                D2c[:, j, k] += D1[:, i] * G[i - 2][j + k]
    out.append((D2c, err))
big = {}
for p, (j, k) in enumerate(C2.C2.pair_list(m)):
    for fi, (D2c, err) in enumerate(out):
        yfd = la.matmul(Yn, D2c[:, j, k]); yerr = la.matmul(np.fabs(Yn), err[:, j, k])
        for i in range(m):
            mid = float(A["G2"][i][p].mid())
            big.setdefault((i, j, k), []).append((abs(yfd[i] - mid) / abs(yfd[i]), yerr[i] / abs(yfd[i])))
print("per file: max over entries with k or j in {4,5} of dev/|FD|, and of Richardson err/|FD|; and the 5 worst entries by dev/|FD|")
for fi in range(len(files)):
    sel = [(v[fi][0], v[fi][1], key) for key, v in big.items() if key[1] >= 4 or key[2] >= 4]
    print(files[fi].split("/")[-1], "max dev/FD %.2e  max err/FD %.2e" % (max(s[0] for s in sel), max(s[1] for s in sel)))
    for s in sorted(sel, reverse=True)[:5]:
        print("   entry (i,j,k)=%s dev/FD %.2e err/FD %.2e" % (s[2], s[0], s[1]))
