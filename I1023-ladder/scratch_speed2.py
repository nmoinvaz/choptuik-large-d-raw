import time,numpy as np,flint,random
from flint import arb,arb_mat
flint.ctx.prec=320
print([m for m in dir(arb_mat) if not m.startswith('_')])
print([m for m in dir(arb) if not m.startswith('_')])
L=13665
v=[arb(random.random())/3 for _ in range(L)]
t=time.time(); V=arb_mat(1,L,v); W=arb_mat(L,1,v); print('make',time.time()-t)
t=time.time(); h=(V*W)[0,0]; print('dot',time.time()-t)
t=time.time(); X=V-V*h; print('axpy',time.time()-t)
t=time.time(); X=X.mid(); print('mid',time.time()-t)
t=time.time(); X=X.transpose(); print('T',time.time()-t)
t=time.time(); X=X.entries(); print('entries',time.time()-t)
t=time.time(); f=[float(x) for x in X]; print('float',time.time()-t)
