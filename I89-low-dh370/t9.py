import sys, time; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
from conv_v import ConvV
z=np.load('/home/nathan/Source/out-89low/states/v_13_90_60.npz')
t=ConvV(int(z['M']),int(z['J']),float(z['a']),float(z['e'])); Y,Z,w=t.unpack(z['x']); L=t.L
Y=Y[:,:2*L+1]; Z=Z[:,:2*L+1]
r=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
sc=(r**np.arange(Y.shape[0]))[:,None]
b=ls.VBasis(t.a,t.e,w,Y.shape[0],L,r=r,mutate=(sys.argv[2] if len(sys.argv)>2 else None))
Ys=Y*sc; t0=time.time()
P,(E,c,Zn)=b.phi(Ys)
print('time',time.time()-t0)
print('|Y-Phi(Y)|',np.abs(P-Ys).max(),'|Z-Zn|',np.abs(Zn-Z*sc).max(), 'max Y',np.abs(Ys).max())
print('E[:4]',np.abs(E[:4,L]),'c[:4]',c[:4,L].real)
print('l1 c^2 weight', np.abs(b.mul(c,c)).sum(1)[:5])
