"""table.py NAME=STATE.npz...: one row per state, with the two smallest singular values of the column-scaled Jacobian and the next one"""
import sys
import numpy as np
from conv_v import ConvV
for spec in sys.argv[1:]:
    k, p = spec.split("=", 1); z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]
    R, Jm = s.res(x, True); D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max()); sv = np.linalg.svd(Jm / D, compute_uv=False); Y = s.unpack(x)[0][0, s.o[s.p]]
    print(f"row {k} D {2 + 1 / s.e:.6g} M {s.M} J {s.J} Delta {2 * np.pi / x[s.n]:.8f} omega {x[s.n]:.6f} A {abs(Y[0]):.5f} h3/A {abs(Y[1] / Y[0]):.4f} |R| {np.linalg.norm(R):.1e} sv {sv[-1]:.2e} {sv[-2]:.2e} next {sv[-3]:.2e}", flush=True)
