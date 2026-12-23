"""is the slow mode's row of V^-1 DJ above the error of the finite differences?"""
import numpy as np, sys
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
p = w.zero(3)
G, _ = w.generator(p, 3)
ev, V = np.linalg.eig(G)
C = w.column_map(p, 3)
slow = int(min((i for i in range(4) if ev[i].imag > 0), key=lambda i: ev[i].imag))
ref = None
for h in (1e-7, 1e-6, 3e-6):
    A = np.linalg.solve(V, w.jump_jacobian(p, 3, w.XI1, h) @ C)
    ref = A if ref is None else ref
    print(f"h {h:g}: row norms " + " ".join(f"{ev[i].imag:+.2f}:{np.linalg.norm(A[i]):.2e}" for i in range(4))
          + f"; slow row sine against h 1e-7 {w.sine(ref[slow], A[slow]):.2e}", flush=True)
