"""the ratios r_7 to r_23 of a state's p1 harmonics, from all its parts, in ladder_reduce's --ratios form: STATE D OUT.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
from octo_corrector import load_o
mp.mp.dps = 80
z, m = load_o(sys.argv[1])
M = int(m["M"])
p = [mp.fsum(mp.mpf(float(q[i])) for q in z) for i in range(M)]
c = {n: mp.fsum(v * mp.expjpi(mp.mpf(n * i) / M) for i, v in enumerate(p)) for n in range(1, 24, 2)}
r = {str(n): [float(mp.re(c[n] / c[n - 2])), float(mp.im(c[n] / c[n - 2]))] for n in range(7, 24, 2)}
json.dump({sys.argv[2]: r}, open(sys.argv[3], "w"))
print("r7", r["7"], "r23", r["23"])
