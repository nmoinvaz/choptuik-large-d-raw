"""low.py OUTDIR SEED2.npz: solutions 1 and 2 at D 74 on the series, for the profile test"""
import sys, numpy as np
from conv_v import ConvV, newton, first
out = sys.argv[1]
q, y, r, u, at = first(74.0, 17, 90, 0.09)
print(1, np.linalg.norm(q.res(y)), 2 * np.pi / y[q.n], abs(q.unpack(y)[0][0, q.L + 1])); np.savez(f"{out}/i1_D74.npz", M=q.M, J=q.J, a=q.a, e=q.e, x=y)
z = np.load(sys.argv[2]); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]
s = ConvV(13, 80, 0.045, t.e); x = newton(s, s.lift(t, x), it=25)[0]; prev = None
for D in (48, 52, 57, 63, 68, 74):
    s2 = ConvV(13, 80, 0.045, 1 / (D - 2)); xp = s2.lift(s, x); y = newton(s2, xp, it=25)[0]; s, x = s2, y
    print(" ", D, np.linalg.norm(s.res(x)), 2 * np.pi / x[s.n], abs(s.unpack(x)[0][0, s.L + 1]), flush=True)
s2 = ConvV(17, 100, 0.045, s.e); x = newton(s2, s2.lift(s, x), it=25)[0]
print(2, np.linalg.norm(s2.res(x)), 2 * np.pi / x[s2.n], abs(s2.unpack(x)[0][0, s2.L + 1])); np.savez(f"{out}/i2_D74.npz", M=s2.M, J=s2.J, a=s2.a, e=s2.e, x=x)
