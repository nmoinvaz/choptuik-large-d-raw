import sys,time,numpy as np,flint
sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
from rt_mp import RTmp
import rt_mpsolve as mps
arb=flint.arb; arb_mat=flint.arb_mat
prec=int(sys.argv[1]);N=int(sys.argv[2])
t=time.time(); rm=RTmp(40.020065,32,N,prec=prec); print('setup',time.time()-t)
d=np.load(S+'/' if False else sys.argv[3])
z=mps.from_dd(d['zh'],d['zl'])
t=time.time(); F=rm.residual_m(z); print('residual_m',time.time()-t, mps.amax(F))
A=arb_mat([[rm.DxT[i,j] for j in range(N+1)] for i in range(N+1)])
w1,w2,w3,w4,mu=rm.unpack_m(z)
t=time.time(); M=arb_mat([list(r) for r in w2]); t1=time.time(); P=M*A; t2=time.time(); R=np.array(P.entries(),dtype=object).reshape(32,N+1); print('mat',t1-t,t2-t1,time.time()-t2)
t=time.time(); R2=w2.dot(rm.DxT); print('dot',time.time()-t, max(abs(float((a-b).mid())) for a,b in zip(R.ravel(),R2.ravel())))
t=time.time(); q=w2*w2; print('elementwise',time.time()-t)
v=z
t=time.time(); s=mps.dot(v,v); print('dot L',time.time()-t); t=time.time(); w=v-s*v; print('axpy',time.time()-t); t=time.time(); mps.mids(w); print('mids',time.time()-t)
lv=list(v)
t=time.time(); s2=arb_mat([lv])*arb_mat([[x] for x in lv]); print('matdot',time.time()-t)
