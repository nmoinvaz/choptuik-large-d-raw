import sys; sys.path.insert(0,'/home/sprite/out361n')
import proto, numpy as np, warnings
warnings.filterwarnings('ignore')
for a in [1.25,1.5,1.75,2.0,2.5]:
  for nu0 in [61]:
    res=[]
    for K in [3.2,3.4,3.6,3.8,4.0,4.2]:
        y,ok,y0=proto.run(K,a,nu0,nu0+60)
        res.append((K,ok))
    print(a,nu0,[ (K,'ok' if ok else '-') for K,ok in res],flush=True)
