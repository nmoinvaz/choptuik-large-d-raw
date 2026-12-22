import sys, numpy as np
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_jac as J, complex_amp as C
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
p = np.array([F3, Fm3])
for f in [1.0, 0.9, 0.8, 0.7, 0.6]:
    J.ARC_FRAC = f
    F, Jm = J.jac_eval(A, F3, Fm3, r1)
    d = np.linalg.solve(Jm, F)
    print(f"f={f}: |F|={np.abs(F)} rel Newton step {np.abs(d/p).max():.2e}", flush=True)
