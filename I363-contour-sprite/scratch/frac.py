import sys, numpy as np
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_jac as J, complex_amp as C
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
print("x", x, "S", q["S"])
for f in [1.0, 0.99, 0.97, 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2]:
    F = J.f_contour(A, np.array([F3, Fm3]), r1, f*r1)[:2]
    print(f"f={f:.2f}  |F| = {np.abs(F)}", flush=True)
