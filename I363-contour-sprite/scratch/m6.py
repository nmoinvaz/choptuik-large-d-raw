import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
S.ProbC.JE = S.make_jac_eval()
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q); p=np.array([F3,Fm3])
for f in (0.7,):
  for be in (0.0, 0.002, 0.02, 0.05, 0.1, 0.2, 0.4, 0.6):
    S.CONTOUR.update(f=f, fu=0.7, beta=be)
    F, Jm = S.ProbC.JE(A, F3, Fm3, r1)
    d = np.linalg.solve(Jm, F)
    print(f"f={f} beta={be}: |F|={np.abs(F).max():.2e} rel Newton step {np.abs(d/p).max():.2e}", flush=True)
