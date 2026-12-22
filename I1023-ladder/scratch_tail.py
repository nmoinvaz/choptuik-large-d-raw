# planted only: fit of lambda to (-1)^m c_m of s^l e^{b s}, exact c_m by quadrature-free recursion in mpmath, by window and order
import numpy as np, mpmath as mp
from scipy.optimize import least_squares
mp.mp.dps=60
mu=0.129106; lam4=21.1275
def ck(l,m): return mp.gammaprod([m-l],[m+l+1])
def series(l,b,m,R=40):   # c_m of s^l e^{b s}: s^(l+r) has 2^-r Gamma(2l+2r+1)/Gamma(l+r-m+1)/Gamma(l+r+m+1)
    return [sum(mp.mpf(b)**r/mp.factorial(r)*mp.mpf(2)**(-r)*(-1)**r*mp.gamma(2*l+2*r+1)/mp.gamma(2*l+1)*ck(l+r,v) for r in range(R)) for v in m]
def fit(y,m,order,k):
    want=-k/mu
    def f(p):
        l=mp.mpc(*p); B=np.array([[complex(mp.gammaprod([int(v)-l-r],[int(v)+l+r+1])/b) for r in range(order+1)] for v,b in zip(m,[abs(q) for q in y])])
        B/=abs(B).max(0); h=np.array([complex(q/abs(q)) for q in y]); r=B@np.linalg.lstsq(B,h,rcond=None)[0]-h
        return np.concatenate([r.real,r.imag])
    q=min((least_squares(f,(a,want),diff_step=1e-6,xtol=1e-12,ftol=1e-15) for a in (17.,21.,25.)),key=lambda q:q.cost)
    return q.x, np.sqrt(2*q.cost/len(m))
for k in (.5,2.5):
  for b in (3,5):
    l=mp.mpc(lam4,-k/mu)
    for m in (np.arange(75,106,3),np.arange(80,121,4)):
        y=series(l,b,[int(v) for v in m])
        for o in (0,1,2,3,4):
            x,r=fit(y,m,o,k); print(f'k {k} b {b} m {m[0]}-{m[-1]} order {o}: {x[0]:.3f} {x[1]:+.3f} (true {lam4} {-k/mu:.3f}) rms {r:.1e}',flush=True)
