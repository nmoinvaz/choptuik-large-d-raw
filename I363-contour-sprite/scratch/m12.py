import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
S.ProbC.JE = S.make_jac_eval()
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q); p=np.array([F3,Fm3])
for (f,be,ga,rm) in [(0.7,-0.1,-0.05,1.0),(0.7,-0.1,0.05,1.0),(0.7,-0.1,-0.1,1.0),(0.7,-0.1,0.0,1.05)]:
    S.CONTOUR.update(f=f,fu=f,beta=be,gam=ga)
    pp=p.copy()
    for it in range(4):
        F,Jm=S.ProbC.JE(A,pp[0],pp[1],r1*rm); d=np.linalg.solve(Jm,F); st=np.max(np.abs(d/pp)); pp=pp-d
        if it==0: first=st
    print(f"f={f} beta={be} gam={ga} rm={rm}: first Newton step {first:.2e} last {st:.1e}; root vs record {np.max(np.abs(pp-p)/np.abs(p)):.2e}", flush=True)
