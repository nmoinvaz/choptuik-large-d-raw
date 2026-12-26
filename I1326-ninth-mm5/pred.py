import numpy as np, os
from conv_fast import ConvF
W=os.path.expanduser('~/Source/out-1326n9/raw/I1326-ninth-mm5/walk8/')
L={D:np.load(W+f'D{D}.npz') for D in (79,83,89,97,110,130)}
x={D:L[D]['x'] for D in L}; e={D:float(L[D]['e']) for D in L}
def pred(ds,t):
    return sum(np.prod([(e[t]-e[j])/(e[i]-e[j]) for j in ds if j!=i])*x[i] for i in ds)
s=ConvF(17,150,0.03,e[130])
for ds in ((97,110),(89,97,110),(83,89,97,110),(79,83,89,97,110)):
    p=pred(ds,130); print(len(ds),'points: Delta miss %.1e, vector miss %.1e, |R| %.1e'%(2*np.pi/p[-1]-2*np.pi/x[130][-1], np.linalg.norm(p-x[130]), np.linalg.norm(s.res(p))),flush=True)
