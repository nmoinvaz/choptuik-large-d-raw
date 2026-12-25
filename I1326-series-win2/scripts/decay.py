"""decay.py STATE.npz...: size of the coefficients of Y by power and by harmonic, and the radius in v"""
import sys, os
import numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); c = s.o[s.p]
    mj = np.abs(Y[:, c]).max(1); mm = np.abs(Y[:, c]).max(0); q = s.report(z["x"]); J = s.J
    rate = (mj[3 * J // 4] / mj[J - 2]) ** (1 / (J - 2 - 3 * J // 4))
    print(f"{os.path.basename(p)}: A {q['A']:.4f} Delta {q['Delta']:.6f} max|Y_j| {mj.max():.1e} at j {mj.argmax()}, last/first {mj[-2] / mj[0]:.1e}, radius_v(last quarter) {rate:.3f}")
    print("    by harmonic 1,5,9,...:", " ".join(f"{c_:d}:{v:.1e}" for c_, v in zip(range(1, s.M + 1, 4), mm[::2] / mm[0])))
