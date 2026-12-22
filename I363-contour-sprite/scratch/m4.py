import sys, numpy as np
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_sing as S, complex_amp_jac as J
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
for sgn in (-1, 1):
    lat = S.Lateral(A, F3, Fm3, r1, sgn)
    ref = None
    print("sgn", sgn, "r0/r1", lat.r0/r1)
    for f in [0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8, 0.9, 0.95, 0.97, 0.99, 1.0]:
        Y = lat.state(r1+0j, fa=f)
        D = lat.m.unpack(Y)[0]
        if ref is None: ref = D
        print(f" f={f:.2f} |D3|={abs(D[lat.m.L+3]):.6e} |D1|={abs(D[lat.m.L+1]):.6e}  rel diff to f=0.4: {np.abs(D-ref).max()/np.abs(ref).max():.2e}", flush=True)
