import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[0]; x,A,F3,Fm3,r1=J.rec_point(q)
lat=S.Lateral(A,F3,Fm3,r1,-1,fa=0.7)
for seed in []:
    s=seed*r1
    for it in range(8):
        Q,dQ,_=lat.ev(s)
        print(it, f"xi/r1={s/r1:.6f} |Q|={abs(Q):.3e} step/r1={abs(Q/dQ)/r1:.3e}")
        s=s+Q/dQ
print("----")
s0=0.9481974920121057*np.exp(-0.0023j)*r1
print(S.newton_pole(lat.ev, s0, r1))
