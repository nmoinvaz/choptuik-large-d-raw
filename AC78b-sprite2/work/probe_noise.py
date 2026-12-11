import sys, math
sys.path.insert(0,'/home/sprite/outac78b/work')
import ec_cont as ec
from flint import arb
u=[arb('0.88693178455894965553'), arb('1.018913918704'), arb(repr(math.log(0.42038155)))]
f0,info=ec.Fvec(u,0.5)
print('F0',f0,info)
for j,name in enumerate(['k','y','lnR0']):
    for h in [1e-4,1e-5,1e-6,1e-7,1e-8,1e-9]:
        up=list(u); up[j]=up[j]+arb(repr(h))
        fp,_=ec.Fvec(up,0.5)
        um=list(u); um[j]=um[j]-arb(repr(h))
        fm_,_=ec.Fvec(um,0.5)
        print(name,'h=%g'%h,'dF/d%s fwd'%name,[(fp[i]-f0[i])/h for i in range(2)],'central',[(fp[i]-fm_[i])/(2*h) for i in range(2)])
