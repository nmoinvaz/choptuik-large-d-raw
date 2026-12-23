import sys,json,time,numpy as np
sys.path.insert(0,'/home/sprite/w363t/solver/inner_stokes')
import complex_amp_sector as S, complex_amp_jac as J, complex_amp_sing as SG, complex_amp_rays as R
cap=float(sys.argv[2]); fn=sys.argv[1]
SG.ProbC.JE = SG.make_jac_eval()
recs=[q for q in R.read_records(fn) if q["stage"]!="fail" and not q["stage"].startswith("stop")]
hist=[(complex(*q["x"]), np.array([complex(*q["u"][0]),complex(*q["u"][1])]), S.du_of(q)) for q in recs[-6:]]
cn=S.Contours(tuple(recs[-1]["contour"]))
x1=hist[-1][0]; x=x1*np.exp(-1j*0.012/12*(-1))  # forward: angle increases
guess=J.predictor(hist,x)
t=time.time()
res=J.tune_point(x,guess,0.2,cls=SG.ProbC,cap=cap,log=lambda s: print(s,flush=True))
print("cap",cap,"ok",res['ok'],"its",res['its'],"sec",round(time.time()-t),"u",res['u'].tolist(), "ge", float(np.max(np.abs(res['u']-guess)/np.abs(res['u']))),flush=True)
