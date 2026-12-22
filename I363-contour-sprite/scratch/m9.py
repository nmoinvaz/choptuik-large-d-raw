import sys, time; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q)
lat=S.Lateral(A,F3,Fm3,r1,-1,fa=0.7,beta=float(sys.argv[3]))
t0=time.time(); P,ns=S.find_poles(lat); print(ns,"seeds",len(P),"poles",f"{time.time()-t0:.0f}s")
for p in sorted(P,key=lambda p:abs(p)): print(f"  {abs(p)/r1:.4f} r1 angle {np.angle(p):+.4f}")
