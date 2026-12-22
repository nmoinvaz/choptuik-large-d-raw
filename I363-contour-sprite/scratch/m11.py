import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[0]; x,A,F3,Fm3,r1=J.rec_point(q); u=np.array([complex(*q['u'][0]),complex(*q['u'][1])])
s0=0.9481974920121057*np.exp(-0.0023j)*r1
P=S.pole_map(x,u,r1,0.7,extra=[s0])
print(sorted((round(abs(p)/r1,4),round(float(np.angle(p)),4)) for p in P))
