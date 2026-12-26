import sys, math, numpy as np
sys.argv=["x","--P=512"]; sys.path.insert(0,"/home/sprite/wballrev/solver/inner_conv")
import review_mode_tail as r
rho, om, Yc, MF = r.load_centre("/home/sprite/in361b/centre_36_m131.json")
Yv=np.zeros((131,r.P),complex); Yv[:131]=r.to_grid(Yc,MF).T
Fx=r.series_fields(Yv.T.copy(),rho,om,MF)
J=80; nb=J+1; ps=np.arange(0,r.P//2,16); th=2*np.pi*ps/r.P
Cs=np.stack([r.build_C(Fx,rho,p,nb) for p in ps])
for (a0,a1,Jc,lab) in ((0.0,0.0,nb,"a=0"),(0.0,0.2,J+1,"a 0->0.2")):
    base=r.weighted_mu(Cs,om,nb,a0,a1,th,Jc,0)
    for eps in (-1e-3,1e-3):
        m=r.weighted_mu(Cs,om*(1+eps),nb,a0,a1,th,Jc,0)
        print(lab,"omega*(1%+.0e): mu change min %.3e max %.3e (mu min %.3f max %.3f)"%(eps,(m-base).min(),(m-base).max(),base.min(),base.max()))
