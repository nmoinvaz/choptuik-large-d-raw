"""timing.py STATE.npz M J A: one residual and one residual with Jacobian and one solve at (M, J, a), timed"""
import sys, time
import numpy as np
from conv_v import ConvV
z = np.load(sys.argv[1]); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); M, J, A = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); q = ConvV(M, J, A, t.e); x = q.lift(t, z["x"])
t0 = time.time(); r = np.linalg.norm(q.res(x)); t1 = time.time(); f, Jm = q.res(x, True); t2 = time.time(); d = np.linalg.solve(Jm, -f); t3 = time.time()
print(f"M {M} J {J}: n {q.n + 1}, res {t1 - t0:.2f} s, res+Jacobian {t2 - t1:.1f} s, solve {t3 - t2:.1f} s, |R| {r:.2e}, |step| {np.abs(d).max():.1e}")
