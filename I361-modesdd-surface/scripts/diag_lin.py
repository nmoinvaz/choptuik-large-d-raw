"""diag_lin.py START J M RHO: is nk_point's block matrix the derivative of its residual? For a short step t in the block only, F(Y - t d) must be (1 - t) F(Y)
on the block when d = X F and X is the inverse of F'. Printed: |F(Y - t d) - (1 - t) F(Y)| / (t |F|), which goes to 0 with t for the right matrix."""
import os
import sys
from fractions import Fraction

import numpy as np

start, J, M, rho = os.path.abspath(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.argv = [sys.argv[0], start, "inf", str(J), str(M), f"--rho={rho}", "--Jc=130", "--Mc=121"]
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import nk_point as N  # noqa: E402
from flint import arb  # noqa: E402

say = lambda *v: print(*v, flush=True)
s = N.Point(arb(0), Fraction(rho), J, M, say)
full, w, Eh = s.load(start)
s.defect([[v.mid() for v in p] for p in s.real(full)], arb(w).mid(), Eh); s.st.derivative_fields()
X = s.inverse(N.Matrices(s.st, J, M, max(M + 14, 41), J + 6, 1e-3))
F = lambda: np.array([complex(z.mid()) for z in s.inblock()] + [0])
F0 = F(); d = X @ F0; Ya0, big0, w0 = s.Ya, s.big, s.w; zero = [[N.Z0] * len(p) for p in big0]; Eh0 = s.st.Eh
say(f"|F| on the block {np.linalg.norm(F0):.3e}, |d| {np.linalg.norm(d):.3e}, omega part {abs(d[-1]):.3e}")
for t in (1e-4, 1e-6, 1e-8, 1e-10):
    s.step_to(t, d, Ya0, zero, w0, Eh0); r = F() - (1 - t) * F0; r[-1] = 0
    say(f"t = {t:.0e}: |F(Y - t d) - (1 - t) F| / (t |F|) = {np.linalg.norm(r) / (t * np.linalg.norm(F0)):.3e}")
