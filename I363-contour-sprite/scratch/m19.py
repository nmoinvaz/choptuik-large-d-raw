import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
sp=[("start",0.7),("arc",0.7,-0.25),("ray",1.16),("arc",1.16,-0.06),("ray",1.0),("arc",1.0,0.0)]
for k in [int(a) for a in sys.argv[2:]]:
    q=recs[k]; x,A,F3,Fm3,r1=J.rec_point(q)
    cl,wh=S.scan_contour(S.Lateral(A,F3,Fm3,r1,-1,fa=0.7),sp)
    print(f"k {k} arg {np.angle(x):.4f} scan {cl:.4f} at xi/r1 = {wh:.4f} (radius {abs(wh):.4f}, angle {np.angle(wh):+.4f})", flush=True)
