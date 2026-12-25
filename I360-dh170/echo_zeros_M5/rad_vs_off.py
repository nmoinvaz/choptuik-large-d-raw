"""rad_vs_off.py BOX FD: for the mixed entries (j in 0, 1; k in 2..5) the offset |mid - FD|, the enclosure radius rad of Y l W(X), and 3 err + 1e-10 |FD| (d2check's own numbers)."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import certify_M2 as C2, la
from flint import arb
bx = json.load(open(sys.argv[1])); fd = json.load(open(sys.argv[2]))
M = bx["M"]; m = M + 1
A = C2.assemble(bx)
D2 = np.array(fd["D2"]); err = np.nan_to_num(np.array(fd["err"]), nan=0.0)
Yn = np.array([[float(A["Y"][i, j].mid()) for j in range(m)] for i in range(m)])
pairs = C2.C2.pair_list(m)
print("pair  median over rows of  offset/|FD|   rad/|FD|   (3err+1e-10|FD|)/|FD|  and  max offset/rad")
for (j, k) in pairs:
    if not (j in (0, 1) and k >= 2): continue
    yfd = la.matmul(Yn, D2[:, j, k]); yerr = la.matmul(np.fabs(Yn), err[:, j, k]); p = pairs.index((j, k))
    off = np.array([abs(yfd[i] - float(A["G2"][i][p].mid())) for i in range(m)]); rad = np.array([float(A["G2"][i][p].rad()) for i in range(m)])
    a = np.abs(yfd)
    print(f"({j},{k})  {np.median(off / a):.2e}  {np.median(rad / a):.2e}  {np.median((3 * yerr + 1e-10 * a) / a):.2e}   max off/rad {np.max(off / rad):.2e}")
