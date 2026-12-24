import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
J, M, M2, dN, dL = sys.argv[1:6]
sys.argv = ["nk_point.py", "x", "inf", J, M, "--rho=1/36", "--Jc=130", "--Mc=121", f"--dN={dN}", f"--dL={dL}", f"--M2={M2}"]
import nk_point as P
from fractions import Fraction
t0 = time.time(); say = lambda *v: print(f"[{time.time() - t0:4.0f} s]", *v, flush=True)
e = P.arb(0); s = P.Point(e, Fraction(1, 36), int(J), int(M), say)
s.newton(*s.load("centre_36_big.json"), 1e-30, 0)
s.defect(s.Ya, s.w, s.st.Eh, True)
o = s.bounds(); mt = s.mt; V = mt.V
X = s.X; col = np.abs(X).sum(0); n = s.n
inb = (mt.jr <= s.J) & (abs(mt.mr) <= s.M); wt = np.ones(len(mt.jr)); wt[inb] = col[:n]
T = max(float((wt[:, None] * np.abs(V[:, c:c + 800])).sum(0).max()) for c in range(0, V.shape[1], 800))
b0 = o["b0"]
say(f"XA {o['XA']:.3e} op {b0.op:.3f} XA*op {o['XA'] * b0.op:.3e}  T(proxy) {T:.3e}  ratio {T / (o['XA'] * b0.op):.2e}")
g = P.g4(len(mt.jr)) * (2 * mt.m_it + 6)
say(f"gamma factor {g:.2e}  m_it {mt.m_it}  err now {o['err']:.3e}  err componentwise(proxy) {T * g:.3e}")
