import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
from conv_v import ConvV
z=np.load('/home/nathan/Source/out-89low/states/v_13_90_60.npz')
t=ConvV(int(z['M']),int(z['J']),float(z['a']),float(z['e'])); Y,Z,w=t.unpack(z['x']); L=t.L; Y=Y[:,:2*L+1]
a=t.a
for r in (0.3,0.4,0.5,0.6,0.7,0.8,0.9):
    b=ls.VBasis(a,t.e,w,Y.shape[0],L,r=r)
    Ys=Y*(r**np.arange(Y.shape[0]))[:,None]
    E,c,Zn=b.fields(Ys)
    c2=b.mul(c,c); one=b.z(); one[0,L]=1; om=one.copy(); om[1,L]=-r
    sym=np.abs(b.mul(om,c2)).sum()/(a*r)
    # sup over the torus
    th=np.linspace(0,2*np.pi,400,endpoint=False)
    zz=r*np.exp(1j*th)
    mu=np.arange(-L,L+1)
    print('r %.2f  ||c||^2/(a r) %.1f  ||(1-v)c^2||/(a r) %.1f  ||c^2||/(a r) %.1f  maxY %.2e  tailc %.1e'%(r,np.abs(c).sum()**2/(a*r),sym,np.abs(c2).sum()/(a*r),np.abs(Ys).max(), np.abs(c[-3:]).sum()))
