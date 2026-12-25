"""lift.py STATE.npz OUT.npz M J: solution 5's conv state lifted to M harmonics and J powers by conv_v's Newton, as a start for conv_center.py."""
import sys
import time

import numpy as np

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
from conv_v import ConvV, newton  # noqa: E402

state, out, M, J = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
z = np.load(state); t = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); t0 = time.time()
q = ConvV(M, J, t.a, t.e); x, r, st = newton(q, q.lift(t, z["x"]), it=10, show=True); h = q.report(x)
print(f"M {M} J {J}: |R| {np.linalg.norm(q.res(x)):.1e} Delta {h['Delta']:.14f} radius {h['radius']:.4f} tail in the harmonic {h['tail_mu']:.1e}  {time.time() - t0:.0f} s", flush=True)
np.savez(out, M=M, J=J, a=t.a, e=t.e, x=x)
