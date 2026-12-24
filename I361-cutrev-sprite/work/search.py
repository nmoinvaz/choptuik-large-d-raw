import numpy as np, ref, sys
from scipy.optimize import minimize
M=int(sys.argv[1]); n=int(sys.argv[2]); rho=41/1024
R=ref.Ref(n,M,rho,3.8); H=R.H
mus=list(range(-M,M+1,2))
def build(x):
    Y=np.zeros((R.n,2*H+1),complex); k=0
    for j in range(R.n):
        for m in mus: Y[j,m+H]=x[k]+1j*x[k+1]; k+=2
    return Y
def val(x):
    Y=build(x); E=R.E(Y); c=R.c(E); nc=np.abs(c).sum(); best=0
    for nu in range(-M-1,M+2,2):
        for l in (0,1):
            d=np.zeros_like(E); d[l,nu+H]=1; dc=R.dc(E,c,d); r=np.abs(dc).sum()/(rho/2)/nc/ (1 if True else 1)
            best=max(best,r)
    return -best
rng=np.random.default_rng(int(sys.argv[3]))
best=0
for t in range(8):
    x0=rng.normal(size=2*len(mus)*n)*float(sys.argv[4])*np.repeat(np.exp(-0.4*np.arange(n)),2*len(mus))
    r=minimize(val,x0,method='Powell',options=dict(maxiter=4000,xtol=1e-3,ftol=1e-4))
    print(t,-r.fun,flush=True)
