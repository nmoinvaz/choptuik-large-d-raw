import sys
sys.path.insert(0,"/Users/nathan/Source/choptuik-360cut/solver/inner_conv")
import simple_zero_check as Z
import mpmath as mp
w=float(Z.SL.W0_arb().mid())
p=[2.72647588563088003,3.88177304253162692686/w,0.14441947847007689,0.01108742588811671]
box,_,pb=Z.box_jacobian(None)
for h in (1e-5,1e-6,1e-7,1e-8):
    g,jj=Z.jump_jacobian(3,pb,w,h,0.3)
    print("xi 0.3 h",h,"column diff to certified",[f"{float(max(abs(jj[i,j]-box[i,j]) for i in range(4))/max(abs(box[i,j]) for i in range(4))):.1e}" for j in range(4)],"max|g|",f"{float(max(abs(x) for x in g)):.1e}",flush=True)
