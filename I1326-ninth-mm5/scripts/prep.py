"""prep.py M J OUTPREFIX K=STATE...: each state lifted to (M, J) at its a and D, for a blend"""
import sys, numpy as np
from conv_v import ConvV
M, J = int(sys.argv[1]), int(sys.argv[2])
for spec in sys.argv[4:]:
    k, p = spec.split("=", 1); z = np.load(p); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); s = ConvV(M, J, t.a, t.e); x = s.lift(t, z["x"])
    np.savez(f"{sys.argv[3]}{k}.npz", M=M, J=J, a=t.a, e=t.e, x=x); print(k, s.report(x)["Delta"], np.linalg.norm(s.res(x)))
