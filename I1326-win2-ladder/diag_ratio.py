import glob, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from ladder_8up_march import values
from ladder_8up_same import own_tail
from ladder_reduce import C
from octo_corrector import load_o
mp.mp.dps = 70
S = {}
for p in glob.glob("states/own_march/D6[3-9]*.npz"):
    z, m = load_o(p)
    if float(m["D_str"]) >= 63.2:
        q = own_tail([C(np.asarray(x)) for x in z[:4]], 48, 5, 23)[1]
        S[mp.mpf(m["D_str"])] = [mp.mpf(v) for n in sorted(q) if n > 5 for v in (q[n].real, q[n].imag)]
Ds = sorted(S)
print("target, largest miss of the ratios, degrees 3 to 8")
for t in Ds[-4:]:
    below = [d for d in Ds if d < t]
    out = []
    for k in range(3, min(9, len(below))):
        v = values([(d, [S[d]]) for d in below[-k - 1:]], t)
        out.append(f"{float(max(abs(a - b) for a, b in zip(v, S[t]))):.1e}")
    print(mp.nstr(t, 10), *out)
