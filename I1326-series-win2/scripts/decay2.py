"""decay2.py STATE.npz...: size of the v^j coefficients (all harmonics) every 10th j, and the report's radius and tails"""
import sys
import numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); h = s.report(z["x"]); r = np.abs(Y).max(axis=1)
    print(f"{p.split('/')[-1]:28s} D {2 + 1 / s.e if s.e else np.inf:.6g} M {s.M} J {s.J}: radius {h['radius']:.3f} tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  |Y_j| at j=0,10,..:", " ".join(f"{v:.0e}" for v in r[::10]))
