"""the Stokes rows of M = 3 at several radii xi1, each against xi1 = 0.2"""
import numpy as np, sys, time
sys.path.insert(0, '/Users/nathan/Source/choptuik-1128s/solver/factored_s')
import join2_weak as w
p = w.zero(3)
G, _ = w.generator(p, 3)
ev, V = np.linalg.eig(G)
C = w.column_map(p, 3)
slow = int(min((i for i in range(4) if ev[i].imag > 0), key=lambda i: ev[i].imag))
other = int(max(range(4), key=lambda i: ev[i].imag))
ref = None
for xi in (0.2, 0.18, 0.19, 0.21, 0.22, 0.24):
    t = time.time()
    A = np.linalg.solve(V, w.stokes(p, 3, xi) @ C)
    ref = A if ref is None else ref
    print(f"xi1 {xi}: slow row sine against 0.2 {w.sine(ref[slow], A[slow]):.2e}, other pair's {w.sine(ref[other], A[other]):.2e} "
          f"({time.time() - t:.0f} s)", flush=True)
