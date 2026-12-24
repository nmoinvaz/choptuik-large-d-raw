import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from octo_corrector import load_o
from ladder_8up_retie import both
mp.mp.dps = 70
files = sys.argv[1:]
out = [both([np.asarray(p) for p in load_o(f)[0][:4]], 48, 5) for f in files]
has0, rule0 = out[0]
_, rule1 = out[1]
for n in sorted(has0):
    a, b = rule0[n] - has0[n], rule1[n] - rule0[n]
    print(n, f"T0 {mp.nstr(has0[n], 8)}  T1-T0 {mp.nstr(a, 4)}  (T2-T1)/(T1-T0) {mp.nstr(b / a, 4) if a else '-'}")
