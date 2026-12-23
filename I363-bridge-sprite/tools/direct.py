import sys, numpy as np, time
sys.path.insert(0,"/home/sprite/w363u/solver/inner_stokes")
import complex_amp_sector as S, complex_amp_jac as J, complex_amp_sing as SG, complex_amp_rays as R
fn, k, r1, cap = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
SG.ProbC.JE = SG.make_jac_eval()
recs=[q for q in R.read_records(fn) if q["stage"]!="fail" and not q["stage"].startswith("stop")]
q=recs[k]; x=complex(*q["x"]); u=np.array([complex(*q["u"][0]),complex(*q["u"][1])])
cn=S.Contours(tuple(q["contour"])); S.R1CONST=r1
t0=time.time()
res=J.tune_point(x,u,r1,cls=SG.ProbC,cap=cap,log=lambda s:print(s,flush=True))
print("ok",res["ok"],"its",res["its"],"move",np.max(np.abs(res["u"]-u)/np.abs(u)),"sec",time.time()-t0)
