import glob, os, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from form_s import scale_s
from ladder_8up_march import values
from octo_corrector import load_o
mp.mp.dps = 70
S = {}
for p in glob.glob("D:/choptuik-ladder8-out/states/boot6/D*.npz"):
    z, m = load_o(p)
    S[mp.mpf(m["D_str"])] = [np.asarray(q) for q in z[:4]]
Ds = sorted(S)
zero = np.zeros(3 * 48 * 7 + 1)
print("target, step, weighted miss of degree 3, 4, 5, 6, 7, 8 from the states just below it")
for target in [d for d in Ds if d > 62.3]:
    below = [d for d in Ds if d < target]
    w = scale_s(zero + 1.0, float(target), 48, 6) - scale_s(zero, float(target), 48, 6)
    want = [mp.fsum(mp.mpf(float(q[i])) for q in S[target]) for i in range(len(zero))]
    miss = []
    for k in range(3, 9):
        v = values([(d, S[d]) for d in below[-k - 1:]], target)
        miss.append(f"{max(float(abs(a - b)) * x for a, b, x in zip(v, want, w)):.1e}")
    print(mp.nstr(target, 10), mp.nstr(target - below[-1], 3), *miss, flush=True)
