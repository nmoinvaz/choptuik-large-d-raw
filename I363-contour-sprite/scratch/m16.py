import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
S.ProbC.JE = S.make_jac_eval()
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
q=recs[int(sys.argv[2])]; x,A,F3,Fm3,r1=J.rec_point(q); p=np.array([F3,Fm3])
specs={
 "f1": None,
 "bulge1.10": [("start",0.7),("arc",0.7,-0.25),("ray",1.10),("arc",1.10,-0.06),("ray",1.0),("arc",1.0,0.0)],
 "bulge1.06": [("start",0.7),("arc",0.7,-0.25),("ray",1.06),("arc",1.06,-0.06),("ray",1.0),("arc",1.0,0.0)],
 "bulge1.15": [("start",0.7),("arc",0.7,-0.25),("ray",1.15),("arc",1.15,-0.06),("ray",1.0),("arc",1.0,0.0)],
}
for name in sys.argv[3:]:
    sp=specs[name]
    S.CONTOUR.update(f=1.0 if sp is None else 0.7,fu=0.7,beta=0.0,gam=0.0,spec=sp)
    F,Jm=S.ProbC.JE(A,F3,Fm3,r1); d=np.linalg.solve(Jm,F)
    print(f"k={sys.argv[2]} arg {np.angle(x):.4f} {name}: first Newton step from the f=1 root {np.max(np.abs(d/p)):.2e}", flush=True)
