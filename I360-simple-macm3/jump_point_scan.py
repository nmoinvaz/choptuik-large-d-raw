import sys
sys.path.insert(0,"/Users/nathan/Source/choptuik-360cut/solver/inner_conv")
import simple_zero_check as Z
import mpmath as mp
w=float(Z.SL.W0_arb().mid())
p=[2.72647588563088003,3.88177304253162692686/w,0.14441947847007689,0.01108742588811671]
for x1 in (0.3,0.2,0.17,0.15,0.13):
    prev=None
    for h in ((1e-8,) if x1==0.3 else (1e-6,1e-7,1e-8)):
        g,jj=Z.jump_jacobian(3,p,w,h,x1)
        d="" if prev is None else f"|J^-1 (previous - J)| {float(mp.mnorm(mp.inverse(jj)*(prev-jj),mp.inf)):.1e}"
        print("xi",x1,"h",h,"sv",f"{Z.smallest_sv(jj):.3e}","newton",f"{float(max(abs(v) for v in mp.lu_solve(jj,g))):.1e}",d,flush=True)
        prev=jj
g,jj=Z.jump_jacobian(3,p,w,1e-7,0.2)
import numpy as np, lateral_np as LN
R,JD,_,_=LN.jump(3,p[1]*w,LN.Fharm(p[0],p[2],p[3]),r1=0.3)
print("lateral_np.jump r1=0.3 (turn at 0.3) at the zero: J1",complex(JD[1]),"J3",complex(JD[3]))
for r1 in (0.25,0.2):
    R,JD,_,_=LN.jump(3,p[1]*w,LN.Fharm(p[0],p[2],p[3]),r1=r1)
    print("lateral_np.jump r1",r1,"at the zero: J1",complex(JD[1]),"J3",complex(JD[3]))
