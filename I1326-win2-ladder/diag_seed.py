import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from form_s import scale_s
from ladder_8up_march import values, miss
from octo_corrector import load_o
mp.mp.dps = 70
o = "D:/choptuik-ladder8-out/"
known = []
for f in ("states/boot6/D59.00000001", "states/boot6/D59.00100001", "states/boot6/D59.00500001"):
    z, m = load_o(o + f + ".npz")
    known.append((mp.mpf(m["D_str"]), [np.asarray(p) for p in z[:4]]))
z, m = load_o(o + "grid/m48_6_59b.npz")
M, K = 48, 6
zero = np.zeros(3 * M * (K + 1) + 1)
w = scale_s(zero + 1.0, 59.0, M, K) - scale_s(zero, 59.0, M, K)
p = values(known, mp.mpf("59"))
seed = [mp.fsum(mp.mpf(float(q[i])) for q in z[:4]) for i in range(len(zero))]
print(f"D 59 seed against the quadratic through three solved points, largest weighted entry: "
      f"{max(float(abs(a - b)) * v for a, b, v in zip(p, seed, w)):.2e}")
for h in ("0.004", "0.008", "0.0136", "0.03"):
    print(f"h {h}: degree 2 and 1 apart by {miss(known, known[-1][0] + mp.mpf(h), w):.2e}")
