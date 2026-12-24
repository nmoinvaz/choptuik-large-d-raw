import sys, json
sys.path.insert(0, "/home/sprite/w361z2/solver/inner_conv")
import numpy as np, nk_pilot as P
from fractions import Fraction
o = json.load(open(sys.argv[1])); rf = float(Fraction(o["rho"])); w = float(o["omega"]); J, M = 70, 31
Jc, Mc = int(sys.argv[2]), int(sys.argv[3])
y = np.zeros((Jc + 1, 2 * Mc + 1), complex)
for j, m, a, b in o["Y"]:
    if j <= Jc and abs(m) <= Mc: y[j, m + Mc] = (a + 1j * b)
s = P.Inner(Jc, Mc, rf, Jc + 30, Mc + 40)
blk = np.zeros(y.shape, bool); blk[:J + 1, Mc - M:Mc + M + 1] = True
for it in range(14):
    f, (c, Wf, Z) = s.F(y, w, True)
    new = np.zeros_like(y); G = -(f - 0)  # f = Y - A(cZ) on N,L grid
    r = (f[:Jc + 1, s.L - Mc:s.L + Mc + 1])
    d = np.where(blk, 0, r)
    y = y - d
    print(it, "defect outside block", abs(d).sum(), flush=True)
t = np.abs(y); print("by harmonic mu=45,55,65,75,85,95:", [f"{t[:, Mc + m].sum():.1e}" for m in (45, 55, 65, 75, 85, 95) if m <= Mc]); print("by power j=100,120,140:", [f"{t[j].sum():.1e}" for j in (100, 120, 140) if j <= Jc])
