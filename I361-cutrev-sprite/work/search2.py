import numpy as np, ref, sys
from scipy.optimize import minimize
M=int(sys.argv[1]); n=int(sys.argv[2]); what=sys.argv[4]; rho=41/1024; w=3.8
R=ref.Ref(n,M,rho,w); H=R.H; mus=list(range(-M,M+1,2))
def build(x):
    Y=np.zeros((R.n,2*H+1),complex); k=0
    for j in range(R.n):
        for m in mus: Y[j,m+H]=x[k]+1j*x[k+1]; k+=2
    return Y
def Bop(W):
    Z=np.zeros_like(W); j=np.arange(n-1)[:,None]; Z[:-1]=2*(j+1)/(rho*(2*j+2+1j*R.mu[None]*w))*W[1:]; return Z
def val(x):
    Y=build(x); E=R.E(Y); c=R.c(E); nc=np.abs(c).sum(); Z=Bop(R.mul(c,Y)); F=Y if what=='W' else Z; nF=np.abs(F).sum(); best=0
    for nu in range(-M-1,M+2,2):
        for l in (0,1,2):
            d=np.zeros_like(E); d[l,nu+H]=1; dc=R.dc(E,c,d); r=np.abs(R.mul(dc,F)).sum()/(rho/2)/nc/nF
            best=max(best,r)
    return -best
rng=np.random.default_rng(int(sys.argv[3])); res=[]
for t in range(6):
    x0=rng.normal(size=2*len(mus)*n)*float(sys.argv[5])*np.repeat(np.exp(-0.4*np.arange(n)),2*len(mus))
    r=minimize(val,x0,method='Powell',options=dict(maxiter=6000,xtol=1e-3,ftol=1e-5)); res.append((-r.fun,r.x)); print(t,-r.fun,flush=True)
b=max(res,key=lambda v:v[0]); np.save(f"planted_{what}_{M}_{n}.npy",b[1]); print("best",b[0])
