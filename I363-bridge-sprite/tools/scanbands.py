import sys, json, numpy as np
sys.path.insert(0,"/home/sprite/w363u/solver/inner_stokes")
import complex_amp_sector as S, complex_amp_sing as SG, complex_amp_rays as R
SG.ProbC.JE = SG.make_jac_eval()
fn=sys.argv[1]; k=int(sys.argv[2])
st=[json.loads(l) for l in open(fn)]; st=[w for w in st if w["stage"]=="ramp" and w.get("src_record")==k][::int(sys.argv[3])]
for w in st:
    x=complex(*w["x"]); u=np.array([complex(*w["u"][0]),complex(*w["u"][1])]); cn=S.Contours(tuple(w["contour"]))
    S.R1CONST=w["r1"]
    which,info=S.check_bands(x,u,w["r1"],cn,float(sys.argv[4]))
    print(f"r1 {w['r1']:.6f} bands {which} lower_mm {info['lower_mm']:.1e} W {info['lower_W']:+.2f} contour {cn.params}",flush=True)
