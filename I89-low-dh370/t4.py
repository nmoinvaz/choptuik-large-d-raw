import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]
f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D
for r in [0.02,0.03,41/1024,0.05,0.06,0.07]:
    Y,Z,w,e,s = ls.load_u(f, r)
    b = ls.Basis(e, w, Y.shape[0], s.L, r=r)
    Yn,(E,c,Zn,P)=ls.phi(b,Y)
    n1=ls.wnorm(c,1.0)
    c2=b.mul(c,c); c4=b.mul(c2,c2); c8=b.mul(c4,c4); c16=b.mul(c8,c8)
    # torus sup: evaluate on |u|=r (x on unit circle), theta on unit circle
    Nx,Nt=256,256
    A=np.zeros((Nx,Nt),complex); A[:c.shape[0],:c.shape[1]]=c
    # harmonic index mu -> exp(i mu theta): place mu at (mu mod Nt)
    A=np.zeros((Nx,Nt),complex)
    for j in range(c.shape[0]):
        for k in range(c.shape[1]): A[j,(k-s.L)%Nt]+=c[j,k]
    val=np.fft.ifft2(A)*Nx*Nt
    sup=np.abs(val).max()
    print(D, 'r %.4f'%r, 'nc2/r %.2f'%(n1**2/r), '|c^2|/r %.2f'%(ls.wnorm(c2,1)/r), '|c^4|^.5/r %.2f'%(ls.wnorm(c4,1)**.5/r), '|c^8|^.25/r %.2f'%(ls.wnorm(c8,1)**.25/r),'|c^16|^.125/r %.2f'%(ls.wnorm(c16,1)**.125/r), 'sup|c|^2/r %.2f'%(sup**2/r), 'e %.5f'%e)
