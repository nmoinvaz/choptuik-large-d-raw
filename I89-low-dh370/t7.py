import sys, time; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]; r=float(sys.argv[2]); qs=[int(v) for v in sys.argv[3].split(',')]; N=int(sys.argv[4])
f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D
Y,Z,w,e,s = ls.load_u(f, r)
pad=lambda F: np.vstack([F,np.zeros((N-F.shape[0],F.shape[1]),complex)])
Y=pad(Y)
b = ls.Basis(e, w, N, s.L, r=r)
Yn,(E,c,Zn,P)=ls.phi(b,Y)
ba = ls.Basis(e, w, N, s.L, r=r, ab=True)
F=ls.Far(b,Y,Zn,E,c,P); Fa=ls.Far(ba,Y,Zn,E,c,P)
for q in qs:
    t=time.time(); h=F.K(F.unit(q,1)); ha=Fa.K(Fa.unit(q,1))
    print('D',D,'r %.4f'%r,'q',q,'exact %.4f abs %.4f'%(ls.wnorm(h,1.0),ls.wnorm(ha,1.0)),'alpha*nc2/r %.4f'%((1/(2*q+1)+e)*ls.wnorm(c,1.0)**2/r),'landing row q-1 exact %.4f'%np.abs(h[q-1]).sum(), '%.0f s'%(time.time()-t),flush=True)
