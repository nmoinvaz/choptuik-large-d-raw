"""sv.py STATE.npz...: |R|, the four smallest singular values of the column-scaled Jacobian, and how much of R lies along the left vectors of the smallest one and two"""
import sys
import numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); R, Jm = s.res(z["x"], True); D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max())
    U, sv, Vt = np.linalg.svd(Jm / D); c = U.T @ R; n = np.linalg.norm(R)
    print(f"{p.replace(chr(92), '/').split('/')[-2]}/{p.replace(chr(92), '/').split('/')[-1]} M {s.M} J {s.J} a {s.a}: |R| {n:.2e}  s_max {sv[0]:.2e}  smallest {sv[-1]:.2e} {sv[-2]:.2e} {sv[-3]:.2e} {sv[-4]:.2e}  |u1.R|/|R| {abs(c[-1]) / n:.3f}  |(u1,u2).R|/|R| {np.hypot(c[-1], c[-2]) / n:.3f}", flush=True)
