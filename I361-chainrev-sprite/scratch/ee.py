import os, sys
from fractions import Fraction
import numpy as np
C = os.path.expanduser("~/out361chainrev/run/c5.json")
sys.argv = ["nk_point.py", C, "inf", "125", "5", "--rho=1/36", "--cut=5", "--chain=1", "--M2=5", "--Jc=175", "--Mc=5", "--dN=160", "--d1=70"]
sys.path.insert(0, os.path.expanduser("~/w361chainrev/solver/inner_conv"))
import nk_point as P
for chain in (True, False):
    if chain: P.kw["chain"] = "1"
    else: P.kw.pop("chain", None)
    s = P.Point(P.arb(0), Fraction(1, 36), 125, 5, lambda *v: None)
    s.newton(*s.load(C), 1e-30, 0); s.defect(s.Ya, s.w, s.st.Eh, True)
    st = s.st; print("chain", chain, "c.e", st.c.e, "E.e", st.E.e, "Y.e", st.Y.e, "|E|", st.E.norm(), "c.norm", st.c.norm(), "W.e", st.W.e, "Z.e", st.Z.e, "G.e", st.G.e)
