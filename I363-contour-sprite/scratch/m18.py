import sys; sys.path.insert(0,'/home/sprite/w363f/solver/inner_stokes')
import numpy as np, complex_amp_sing as S, complex_amp_jac as J
recs=[q for q in J.records(sys.argv[1]) if q['stage']!='fail']
k=int(sys.argv[2]); q=recs[k]
for b1,Rb,b2 in [(-0.25,1.08,-0.06),(-0.25,1.05,-0.06),(-0.25,1.03,-0.06),(-0.25,1.02,-0.06),(-0.3,1.04,-0.06),(-0.25,1.13,-0.06),(-0.25,1.2,-0.06)]:
    sp=[("start",0.7),("arc",0.7,b1),("ray",Rb),("arc",Rb,b2),("ray",1.0),("arc",1.0,0.0)]
    st=S.class_check(q,sp)
    print(f"k {k} spec {b1},{Rb},{b2}: Newton step {st:.1e} {'CLASS' if st<1e-7 else ''}", flush=True)
