import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
for k in [int(a) for a in sys.argv[2:]]:
    q=recs[k]; x,A,F3,Fm3,r1=J.rec_point(q)
    lat=S.Lateral(A,F3,Fm3,r1,-1,fa=0.7)
    for th in (0.0, -0.005, -0.01, -0.02, -0.04):
        sc=lat.radial_scan(th,1.5*r1,n=600)
        r=np.array([t[0] for t in sc])/r1; z=np.array([abs(t[1]) for t in sc])/r1; Qa=np.array([t[2] for t in sc])
        loc=[i for i in range(1,len(r)-1) if z[i]<z[i-1] and z[i]<z[i+1] and z[i]<0.05]
        print("k",k,"arg",round(float(np.angle(x)),4),"reached r/r1 =",r[-1].round(3), " minima |Q/Q'|/r1<0.05 at:", [(round(r[i],4), round(z[i],4), f"{Qa[i]:.1e}") for i in loc], flush=True)
