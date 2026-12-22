import sys, numpy as np, time
sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import complex_amp_sing as S, complex_amp_jac as J
recs = J.records(sys.argv[1]); q = recs[int(sys.argv[2])]
x, A, F3, Fm3, r1 = J.rec_point(q)
lat = S.Lateral(A, F3, Fm3, r1, int(sys.argv[3]))
for th in [0.0, -0.1, -0.4, -0.8, -1.17]:
    t0=time.time()
    try:
        sc = lat.radial_scan(th, 1.5*r1, n=60)
        v=[abs(z)/r1 for _,z in sc]
        print(th, f"{time.time()-t0:.1f}s", "min", min(v), "at", sc[int(np.argmin(v))][0]/r1, flush=True)
    except Exception as e:
        print(th, "fail", e, f"{time.time()-t0:.1f}s", flush=True)
