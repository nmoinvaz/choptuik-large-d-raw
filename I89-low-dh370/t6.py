import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]; f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D
r0=0.05
Y,Z,w,e,s = ls.load_u(f, r0)           # c from this basis: coefficients scaled by r0^j
b = ls.Basis(e, w, Y.shape[0], s.L, r=r0)
Yn,(E,c,Zn,P)=ls.phi(b,Y)
cu = c*(1.0/r0)**np.arange(c.shape[0])[:,None]    # unscaled u coefficients
J=cu.shape[0]; Lh=s.L; Nphi,Nth=512,128
th=np.arange(Nth)*2*np.pi/Nth; mu=np.arange(-Lh,Lh+1)
ph=np.exp(1j*mu[None,:]*th[:,None])          # (Nth, 2L+1)
def cval(u):                                  # u array (Nphi,) -> (Nphi,Nth)
    acc=np.zeros((len(u),len(mu)),complex)
    for j in range(J-1,-1,-1): acc=acc*u[:,None]+cu[j][None,:]
    return acc@ph.T
best={}
for a in [0.03,0.045,0.06,0.08,0.1]:
  for rv in [0.2,0.3,0.4,0.5,0.55]:
    if a*rv/(1-rv)>0.078: continue
    v=rv*np.exp(2j*np.pi*np.arange(Nphi)/Nphi); u=a*v/(1-v)
    cv=cval(u)           # (Nphi,Nth)
    g=(1-v)[:,None]*cv**2
    G=np.fft.fft2(g)/(Nphi*Nth)       # coefficients: power index k (FFT axis0), harmonic
    # v-power k>=0 only; negative freq should vanish
    neg=np.abs(G[Nphi//2:,:]).sum()
    l1=np.abs(G).sum(); sup=np.abs(g).max()
    # ell1 of c itself
    Gc=np.abs(np.fft.fft2(cv)/(Nphi*Nth)).sum()
    print('a %.3f rv %.2f  u-disc [%.4f,%.4f]  l1((1-v)c^2)/(a r) %.2f  sup/(a r) %.2f  (neg-power leak %.1e)  l1(c)^2(1+r)/(a r) %.2f'%(a,rv,-a*rv/(1+rv),a*rv/(1-rv),l1/(a*rv),sup/(a*rv),neg,Gc**2*(1+rv)/(a*rv)))
