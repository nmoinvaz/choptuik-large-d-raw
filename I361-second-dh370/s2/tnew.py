import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
J, M, M2, dN, dL = sys.argv[1:6]
sys.argv = ["nk_point.py", "x", "inf", J, M, "--rho=1/36", "--Jc=130", "--Mc=121", f"--dN={dN}", f"--dL={dL}", f"--M2={M2}"]
import nk_point as P
from fractions import Fraction
t0 = time.time(); say = lambda *v: print(f"[{time.time() - t0:4.0f} s]", *v, flush=True)
s = P.Point(P.arb(0), Fraction(1, 36), int(J), int(M), say)
s.newton(*s.load("centre_36_big.json"), 1e-30, 0)
s.defect(s.Ya, s.w, s.st.Eh, True)
o = s.bounds(); mt = s.mt
say(f"R {o['R']:.2e} AG.e {s.st.AG.e:.2e} XA {o['XA']:.3e} err {o['err']:.3e} cut {o['cut']:.2e} high {o['high']:.4f} wide {o['wide']:.4f} zw {o['zw']:.3f}")
z = o["z"]; say(f"block {z[s.inside].max():.4f} near {z[~s.inside].max():.4f}")
