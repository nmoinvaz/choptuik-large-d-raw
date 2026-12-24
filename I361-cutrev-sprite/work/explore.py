import sys, os
sys.path.insert(0, os.path.expanduser("~/w361cutrev/solver/inner_conv"))
START = sys.argv[1]; CUT = int(sys.argv[2]); M2 = sys.argv[3]; MB = int(sys.argv[4]); J = int(sys.argv[5])
sys.argv = [sys.argv[0], START, "inf", str(J), str(MB), "--Jc=44", f"--Mc={CUT}", f"--cut={CUT}", "--dN=40", "--d1=6", "--dm=6", f"--M2={M2}", "--rho=41/1024", "--goal=1e-14"]
import numpy as np
import nk_point as K
from fractions import Fraction
fr = Fraction("41/1024"); e = K.arb(0); s = K.Point(e, fr, J, MB, lambda *v: None)
s.newton(*s.load(START), 1e-14, 20)
s.defect(s.Ya, s.w, s.st.Eh, True)
o = s.bounds(); st = s.st; mt = s.mt
print("Z parts: block/next", o["z"].max(), "high", o["high"], "wide", o["wide"], "zw", o["zw"], "XA", o["XA"], "Xn", o["Xn"], "R", o["R"])
for k in ("E","c","W","G","Z","Y","P"):
    F = getattr(st, k); print(k, "N", F.N, "L", F.L, "e", F.e, "norm", F.norm())
print("AG.e", st.AG.e, "YY.e", st.YY.e)
print("n", {k: round(v,4) for k, v in o["b0"].n.items()})
print("M2", s.M2, "Lm", mt.Lm, "N1", mt.N1, "nc", mt.nc, "V", mt.V.shape)
