import sys, math, numpy as np
sys.argv=["x"]; sys.path.insert(0,"/home/sprite/wballrev/solver/inner_conv")
import review_mode_tail as r
rho, om, Yc, MF = r.load_centre("/home/sprite/in361b/centre_36_m131.json")
Yv = np.zeros((131, r.P), complex); Yv[:131] = r.to_grid(Yc, MF).T
Fx = r.series_fields(Yv.T.copy(), rho, om, MF)
J=int(sys.argv[1]) if len(sys.argv)>1 else 40
nb=J+1; ps=np.arange(0, r.P//2, 4)   # theta = 2 pi p / P in [0,pi)
th=2*np.pi*ps/r.P
Cs=np.stack([r.build_C(Fx,rho,p,nb) for p in ps]); 
mu=r.weighted_mu(Cs, om, nb, 0.0, 0.0, th, nb, 0)
h=th[1]-th[0]
print("J",J,"theta pts",len(th),"min mu",mu.min(),"max mu",mu.max(),"I0 =",mu.sum()*h)
cs=np.concatenate([[0],np.cumsum(mu)*h])
best=max(cs[j]-cs[i] for i in range(len(cs)) for j in range(i,len(cs)))
print("max over r<s of int_r^s mu =",best,"; max int_0^s =",cs.max(),"; I0 =",cs[-1])
neg=(mu<0).sum(); print("negative cells",neg)
