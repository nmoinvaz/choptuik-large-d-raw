import sys, numpy as np, time
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_sing as S, complex_amp_jac as J
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
for sgn in (-1, 1):
    print("r0/r1", S.Lateral(A,F3,Fm3,r1,sgn).r0/r1)
    lat = S.Lateral(A, F3, Fm3, r1, sgn, fa=float(sys.argv[3]))
    t0 = time.time()
    P, ns = S.find_poles(lat)
    print(f"sgn {sgn}: {ns} seeds, {len(P)} poles, {time.time()-t0:.0f}s")
    for p in sorted(P, key=lambda p: abs(p)):
        sl = S.exponents(lat.ev, p, r1)
        print(f"  {abs(p)/r1:.4f} r1 at angle {np.angle(p):+.4f}  slopes D {sl[:4].round(2)} S {sl[4:8].round(2)} c {sl[8:13].round(2)} Q {sl[-1]:.3f}")
