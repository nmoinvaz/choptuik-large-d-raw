import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
S.ProbC.JE = S.make_jac_eval()
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q); p=np.array([F3,Fm3])
for be in [float(a) for a in sys.argv[3:]]:
    S.CONTOUR.update(f=0.7,fu=0.7,beta=be,gam=0.0)
    F,Jm=S.ProbC.JE(A,F3,Fm3,r1); d=np.linalg.solve(Jm,F)
    print(f"k={sys.argv[2]} arg {np.angle(x):.4f} beta={be}: first Newton step from the f=1 root {np.max(np.abs(d/p)):.2e}", flush=True)
