import sys, numpy as np
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_sing as S, complex_amp_jac as J
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
sgn=int(sys.argv[3])
lat = S.Lateral(A, F3, Fm3, r1, sgn)
for th in [float(a) for a in sys.argv[4:]]:
    print("theta", th)
    for fa in (0.4, 0.5):
        sc = lat.radial_scan(th, 0.8*r1, n=21, fa=fa)
        print(" fa", fa, " ".join(f"{r/r1:.2f}:{a:.1e}" for r,z,a in sc))
