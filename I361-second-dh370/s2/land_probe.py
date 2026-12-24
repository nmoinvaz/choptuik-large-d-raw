import sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
sys.argv = ["nk_point.py", "x", "inf", "12", "11", "--rho=1/32", "--Jc=40", "--Mc=31", "--dN=20", "--dL=30", "--M2=31", "--dm=10", "--d1=8"]
import nk_point as P
from fractions import Fraction
s = P.Point(P.arb(0), Fraction(1, 32), 12, 11, lambda *a: None)
s.newton(*s.load("/home/nathan/Source/out-361nk/s2/centre_32.json"), 1e-30, 0); s.defect(s.Ya, s.w, s.st.Eh, True)
o = s.bounds(); mt = s.mt; jj, mc = mt.cols; n = s.n
col = np.abs(s.X).sum(0); inb = (mt.jr <= s.J) & (abs(mt.mr) <= s.M); wt = np.ones(len(mt.jr)); wt[inb] = col[:n]
M2 = s.M2; print("M2", M2, "M", s.M, "Z cols", o["z"].max())
for k in (0, 2, 4, 6):
    sel = np.nonzero(mc == M2 - k)[0]
    lhs = np.array([(wt[inb] * np.abs(mt.V[inb, c])).sum() for c in sel])
    rhs = o["land"](M2 - 2 - k)
    print(f"mu0 = M2 - {k}: columns {len(sel)}, largest weighted mass into block rows {lhs.max():.3e}, land(M2 - 2 - {k}) {rhs:.3e}, ratio {lhs.max() / rhs:.3e}")
