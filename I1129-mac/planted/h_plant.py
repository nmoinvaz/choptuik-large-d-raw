"""#1129: planted inputs for h_join.py. From REF, writes OUT.npz with every order >= N of every field scaled by KAPPA
(the move is then exactly (kappa - 1) A_1, linear), for checking h_join's C1 and C2 logic.
Usage: h_plant.py REF.npz KAPPA OUT.npz"""
import sys
from decimal import Decimal, getcontext
import numpy as np

getcontext().prec = 1000
ref, kap, out = sys.argv[1], Decimal(sys.argv[2]), sys.argv[3]
r = np.load(ref)
d = {k: r[k] for k in r.keys()}
N = int(round((float(d["D"]) - 2) / 2))
for f in ("U", "V", "X", "c", "G"):
    a = d[f].astype(object)
    for k in range(N, a.shape[0]):
        a[k] = [str(Decimal(s) * kap) for s in a[k]]
    d[f] = np.array(a.tolist(), dtype=str)
np.savez(out, **d)
