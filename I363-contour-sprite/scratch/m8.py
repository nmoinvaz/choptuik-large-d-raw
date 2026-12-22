import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
S.ProbC.JE = S.make_jac_eval()
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
for k in [int(a) for a in sys.argv[2:]]:
    q=recs[k]; x,A,F3,Fm3,r1=J.rec_point(q); p=np.array([F3,Fm3])
    for be in (0.0, -0.02, -0.1):
        S.CONTOUR.update(f=0.7, fu=0.7, beta=be)
        F, Jm = S.ProbC.JE(A, F3, Fm3, r1)
        d = np.linalg.solve(Jm, F)
        print(f"k={k} arg {np.angle(x):.4f} beta={be}: |F|={np.abs(F).max():.2e} rel Newton step {np.abs(d/p).max():.2e}", flush=True)
