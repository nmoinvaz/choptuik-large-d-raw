import sys, time; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]; r=float(sys.argv[2]); q=int(sys.argv[3]); N=int(sys.argv[4]); mm=int(sys.argv[5])
f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D
Y,Z,w,e,s = ls.load_u(f, r)
Y=np.vstack([Y,np.zeros((N-Y.shape[0],Y.shape[1]),complex)])
b = ls.Basis(e, w, N, s.L, r=r)
Yn,(E,c,Zn,P)=ls.phi(b,Y)
F=ls.Far(b,Y,Zn,E,c,P)
for nu in (1,3):
    h=F.unit(q,nu); out=[]
    for m in range(mm):
        h=F.K(h); out.append(ls.wnorm(h,1.0))
    print('D',D,'r %.3f'%r,'q',q,'nu',nu,'norms',np.round(out,3),'rates',np.round([o**(1/(i+1)) for i,o in enumerate(out)],3),flush=True)
