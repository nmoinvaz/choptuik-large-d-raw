import sys, time; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
for k in [int(a) for a in sys.argv[2:]]:
    q=recs[k]; x,A,F3,Fm3,r1=J.rec_point(q)
    lat=S.Lateral(A,F3,Fm3,r1,-1,fa=1e9,beta=0.0)
    t0=time.time(); P,ns=S.find_poles_polar(lat, rho_f=(0.7,1.3), nrho=25, th_range=(-0.9,0.3))
    print("k",k,"arg",round(float(np.angle(x)),4),ns,"seeds",len(P),"poles",f"{time.time()-t0:.0f}s", flush=True)
    for p in sorted(P,key=lambda p:np.angle(p)): print(f"   radius {abs(p)/r1:.4f} angle {np.angle(p):+.4f}", flush=True)
