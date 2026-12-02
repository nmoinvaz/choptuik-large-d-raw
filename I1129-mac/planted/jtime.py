"""#1129 held item: the cost of one residual (od) and one Jacobian (jacobian_s with 2, 4 or 8 parts) of hp's full
solver at a start, by kfreeze and ks. Reported only (no bar).
Usage: jtime.py START.npz --ksf=K --kfreeze=C --parts=2[,4]"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402

q = b.q
z0, mt, M, L, D, N, ksf = b.start(sys.argv[1])
b.head("jtime", sys.argv[1], mt, ksf, N)
s = q.solver(mt, D, ksf, q.AF)
t0 = time.time()
F = s.residual_s([np.ascontiguousarray(p) for p in z0])
print(f"residual_s od: {time.time() - t0:.1f} s", flush=True)
for parts in [int(x) for x in b.opt("parts", "2").split(",")]:
    t0 = time.time()
    J = s.jacobian_s([np.ascontiguousarray(p) for p in z0[:parts]], 0, None)
    print(f"jacobian_s with {parts} parts: {time.time() - t0:.1f} s; {len(J)} parts of shape {np.asarray(J[0]).shape}",
          flush=True)
