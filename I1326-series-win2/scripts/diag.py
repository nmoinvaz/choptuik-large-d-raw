"""diag.py NAME=STATE.npz...: radius in v, tails in J and mu, |R| at the solved size, the same state at J + 20 with zeros and |R| there, that over sigma_2 (the second smallest
singular value of the column-scaled Jacobian at the solved size), and the change of Delta by one linear Newton step at J + 20 (a linear estimate of the J truncation)"""
import sys, time
import numpy as np
from conv_v import ConvV
t0 = time.time()
for spec in sys.argv[1:]:
    k, p = spec.split("=", 1); z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]; h = s.report(x)
    R, Jm = s.res(x, True); D = np.linalg.norm(Jm, axis=0); D = np.maximum(D, 1e-8 * D.max()); sv = np.linalg.svd(Jm / D, compute_uv=False); del Jm
    b = ConvV(s.M, s.J + 20, s.a, s.e); y = b.lift(s, x); Rb, Jb = b.res(y, True); d = np.linalg.solve(Jb, -Rb); shift = 2 * np.pi / (y[b.n] + d[b.n]) - h["Delta"]
    print(f"diag {k} M {s.M} J {s.J} a {s.a} Delta {h['Delta']:.8f} radius {h['radius']:.4f} tail_j {h['tail_j']:.1e} tail_mu {h['tail_mu']:.1e} |R| {np.linalg.norm(R):.1e} |R J+20| {np.linalg.norm(Rb):.1e} sigma_2 {sv[-2]:.1e} ratio {np.linalg.norm(Rb) / sv[-2]:.1e} linear_dDelta {shift:+.2e} {time.time() - t0:.0f} s", flush=True)
