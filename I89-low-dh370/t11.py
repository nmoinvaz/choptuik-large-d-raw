import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]; r=float(sys.argv[2]); q=int(sys.argv[3]); N=int(sys.argv[4]); mm=int(sys.argv[5])
Y,Z,w,e,s = ls.load_u('/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D, r)
Y=np.vstack([Y,np.zeros((N-Y.shape[0],Y.shape[1]),complex)])
b = ls.Basis(e, w, N, s.L, r=r)
Yn,(E,c,Zn,P)=ls.phi(b,Y); F=ls.Far(b,Y,Zn,E,c,P)
l2=lambda h: float(np.sqrt((np.abs(h)**2).sum()))
for nu in (1,):
    h=F.unit(q,nu); out1=[];out2=[]
    for m in range(mm):
        h=F.K(h); out1.append(ls.wnorm(h,1.0)); out2.append(l2(h))
    print('D',D,'r %.3f'%r,'q',q,'l1',np.round(out1,3),'l2',np.round(out2,3),flush=True)
