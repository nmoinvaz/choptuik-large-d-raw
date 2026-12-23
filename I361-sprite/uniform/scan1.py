import sys; sys.path.insert(0,'/home/sprite/out361n')
import proto, numpy as np, warnings
warnings.filterwarnings('ignore')
for a in [2.0,3.0,4.0]:
  for nu0 in [21,61,101]:
    res=[]
    for K in [3.4,3.8,4.2,4.6,5.0,5.5]:
        y,ok,y0=proto.run(K,a,nu0,nu0+60)
        res.append((K,ok))
    print(a,nu0,[ (K,'ok' if ok else '-') for K,ok in res],flush=True)
