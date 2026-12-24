import sys
sys.path.insert(0,"/Users/nathan/Source/choptuik-360cut/solver/inner_conv")
import simple_zero_check as Z
import mpmath as mp
w=float(Z.SL.W0_arb().mid())
p=[2.72647588563088003,3.88177304253162692686/w,0.14441947847007689,0.01108742588811671]
import json, certify_M as CM
from flint import ctx
mp.mp.dps=40
box,rad,_=Z.box_jacobian(None)
bx=json.load(open("/Users/nathan/Source/choptuik-360cut/solver/proof/data/A_M_box_M3_1e-10.json"))
ctx.prec=CM.KPREC
_,_,_,var=CM.CL.load_lohner(bx["sets"])
X=mp.matrix([[float(x.mid()) for x in r] for r in CM.apply_var(CM.jump_rows(CM.CS.SysM(3)),var)])
for name,A in (("certified, in (A, wf, B3, C3)",box),("certified, in the box's chart",X)):
    s=mp.svd_r(A,compute_uv=False)
    print(name,"singular values",[mp.nstr(x,4) for x in s],"condition",mp.nstr(s[0]/s[len(s)-1],3),"scaled smallest sv",f"{Z.smallest_sv(A):.3e}")
