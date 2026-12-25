"""diag_step.py START J M RHO: at the start of nk_point's iteration, how the correction X F changes for a step of length t taken (a) in the block only,
(b) outside it only (the plain update Y -= F there), (c) both. For a right inverse X, (a) shortens it by about 1 - t. Also the same after (b) is taken first."""
import sys
from fractions import Fraction

import numpy as np

start, J, M, rho = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
sys.argv = [sys.argv[0], start, "inf", str(J), str(M), f"--rho={rho}", "--Jc=130", "--Mc=121", "--trace=1"]
import nk_point as N
from flint import arb

say = lambda *v: print(*v, flush=True)
s = N.Point(arb(0), Fraction(rho), J, M, say)
full, w, Eh = s.load(start)
s.defect([[v.mid() for v in p] for p in s.real(full)], arb(w).mid(), Eh); s.st.derivative_fields()
X = s.inverse(N.Matrices(s.st, J, M, max(M + 14, 41), J + 6, 1e-3))
corr = lambda: X @ np.array([complex(z.mid()) for z in s.inblock()] + [0])
d = corr(); Ya0, big0, w0 = s.Ya, s.big, s.w
zero = [[N.Z0] * len(p) for p in big0]
nd = np.linalg.norm(d)
say(f"|d| = {nd:.3e}; |X| largest column sum {np.abs(X).sum(0).max():.2e}")
for t in (1 / 64, 1.0):
    for name, dd, bb in (("block only", d, zero), ("outside only", 0 * d, big0), ("both", d, big0)):
        s.step_to(t, dd, Ya0, bb, w0, s.st.Eh)
        c = corr()
        say(f"t = {t:.4f}, {name:12s}: |X F| / |d| = {np.linalg.norm(c) / nd:.3f}, |X F - (1 - t) d| / (t |d|) = {np.linalg.norm(c - (1 - t) * d) / (t * nd):.3f}")
