import sys,time,json,numpy as np
sys.path.insert(0,'/home/sprite/w363t/solver/inner_stokes')
import complex_amp_sector as S, complex_amp_jac as J, complex_amp_sing as SG, complex_amp_rays as R
orig=SG.contour_path
T={1:0.0,-1:0.0}
def timed(m,Z,nt,sgn,r0,r1,rtol):
    t=time.time(); out=orig(m,Z,nt,sgn,r0,r1,rtol); T[sgn]+=time.time()-t; return out
SG.contour_path=timed
SG.ProbC.JE = SG.make_jac_eval()
fn=sys.argv[1]
recs=[q for q in R.read_records(fn) if q["stage"]!="fail" and not q["stage"].startswith("stop")]
q=recs[-1]; x=complex(*q['x']); u=np.array([complex(*q['u'][0]),complex(*q['u'][1])])
S.Contours(tuple(q['contour']))
pr=SG.ProbC(x,0.2); p=pr.to_p(u)
t=time.time(); F,Jm=pr.fj(p); print("fj sec",time.time()-t,"upper(+1)",T[1],"lower(-1)",T[-1])
T[1]=T[-1]=0; t=time.time(); F=pr.f(p); print("f sec",time.time()-t,"upper",T[1],"lower",T[-1])
