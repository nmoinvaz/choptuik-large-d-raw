import sys,time,json,numpy as np
sys.path.insert(0,'/home/sprite/w363t/solver/inner_stokes')
import complex_amp_sector as S, complex_amp_jac as J, complex_amp_sing as SG, complex_amp_rays as R
SG.ProbC.JE = SG.make_jac_eval()
recs=[q for q in R.read_records(sys.argv[1]) if q["stage"]!="fail" and not q["stage"].startswith("stop")]
q=recs[-1]; x=complex(*q['x']); u=np.array([complex(*q['u'][0]),complex(*q['u'][1])])
S.Contours(tuple(q['contour']))
pr=SG.ProbC(x,0.2); p=pr.to_p(u)
out={}
for par in (False,True):
    SG.PAR2=par
    t=time.time(); F,Jm=pr.fj(p); t1=time.time()-t
    t=time.time(); F2=pr.f(p); t2=time.time()-t
    out[par]=(F,Jm,F2); print("PAR2",par,"fj",round(t1,1),"f",round(t2,1),flush=True)
print("identical:",np.array_equal(out[False][0],out[True][0]),np.array_equal(out[False][1],out[True][1]),np.array_equal(out[False][2],out[True][2]))
