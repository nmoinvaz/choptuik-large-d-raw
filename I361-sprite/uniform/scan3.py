import sys; sys.path.insert(0,'/home/sprite/out361n')
import proto, numpy as np, warnings
warnings.filterwarnings('ignore')
proto.theta=0.53; proto.k1,proto.k2,proto.k3,proto.k4=0.55,0.09,0.53,0.10
for a in [1.5,2.0]:
  for nu0 in [61,151]:
    res=[]
    for K in [3.6,3.8,4.0,4.2,4.5,5.0]:
        y,ok,y0=proto.run(K,a,nu0,nu0+60)
        res.append((K,ok))
    print(a,nu0,[ (K,'ok' if ok else '-') for K,ok in res],flush=True)
