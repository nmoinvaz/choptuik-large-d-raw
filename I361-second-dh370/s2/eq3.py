import sys, hashlib, numpy as np
which, J, M, M2 = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
d = "/home/nathan/Source/out-361nk/s2/old2/solver/inner_conv" if which == "old" else "/home/nathan/Source/choptuik-361nk/solver/inner_conv"
sys.path.insert(0, d)
sys.argv = ["nk_point.py", "x", "inf", J, M, "--rho=1/32", "--Jc=40", "--Mc=31", "--dN=20", "--dL=30", f"--M2={M2}", "--dm=10", "--d1=8"]
import nk_point as P
from fractions import Fraction
s = P.Point(P.arb(0), Fraction(1, 32), int(J), int(M), lambda *a: None)
s.newton(*s.load("/home/nathan/Source/out-361nk/s2/centre_32.json"), 1e-30, 0); s.defect(s.Ya, s.w, s.st.Eh, True); s.st.derivative_fields()
mt = P.Matrices(s.st, s.J, s.M2, s.Lm, s.N1, 1e-3)
print(which, P.__file__, mt.V.shape, hashlib.sha256(mt.V.tobytes()).hexdigest()[:16], mt.m_it, mt.rem)
if which == "new":
    wt = np.random.default_rng(1).random(len(mt.jr)); t = mt.weighted(wt)
    # direct check: |V| <= pabs entrywise, and the column sums of wt*|V| are below t
    ref = (wt[:, None] * np.abs(mt.V)).sum(0); print("weighted ok", bool((t >= ref * (1 - 1e-12)).all()), "min t/ref", float((t / ref).min()), "max", float((t / ref).max()))
