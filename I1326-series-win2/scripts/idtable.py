"""idtable.py LABEL=STATE.npz...: Delta, omega = 2 pi / Delta, the series' A, h3/A and |R| of stored states"""
import sys
import numpy as np
from conv_v import ConvV
print("state M J a Delta omega A h3/A |R|")
for spec in sys.argv[1:]:
    k, p = spec.split("=", 1); z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y = s.unpack(z["x"])[0][0, s.o[s.p]]; w = z["x"][s.n]
    print(k, s.M, s.J, s.a, f"{2 * np.pi / w:.6f} {w:.6f} {abs(Y[0]):.4f} {abs(Y[1] / Y[0]):.4f} {np.linalg.norm(s.res(z['x'])):.1e}", flush=True)
