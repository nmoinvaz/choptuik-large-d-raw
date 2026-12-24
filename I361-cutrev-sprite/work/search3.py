import numpy as np, ref, sys
from scipy.optimize import minimize
M=int(sys.argv[1]); n=int(sys.argv[2]); seed=int(sys.argv[3]); what=sys.argv[4]; amp=float(sys.argv[5]); rho=41/1024
R=ref.Ref(n,M,rho,3.8); H=R.H; mus=list(range(-M,M+1,2)); nm=len(mus)
def build(x):
    Y=np.zeros((R.n,2*H+1),complex); k=0
    for j in range(R.n):
        for m in mus: Y[j,m+H]=x[k]+1j*x[k+1]; k+=2
    return Y
def Bop(W,w):
    Z=np.zeros_like(W); j=np.arange(n-1)[:,None]; Z[:-1]=2*(j+1)/(rho*(2*j+2+1j*R.mu[None]*w))*W[1:]; return Z
def val(x):
    w=abs(x[-1])+0.05; Y=build(x[:-1]); E=R.E(Y); c=R.c(E); nc=np.abs(c).sum(); Z=Bop(R.mul(c,Y),w)
    best=0
    for nu in range(-M-1,M+2,2):
        for l in range(0,min(n,4)):
            d=np.zeros_like(E); d[l,nu+H]=1; dc=R.dc(E,c,d)
            rW=np.abs(R.mul(dc,Y)).sum()/(rho/2)/nc/np.abs(Y).sum(); rG=np.abs(R.mul(dc,Z)).sum()/(rho/2)/nc/np.abs(Z).sum()
            r={'W':rW,'G':rG,'both':min(rW,rG)}[what]
            best=max(best,r)
    return -best
rng=np.random.default_rng(seed); res=[]
for t in range(10):
    x0=np.concatenate([rng.normal(size=2*nm*n)*amp*np.repeat(np.exp(-0.5*np.arange(n)),2*nm),[rng.uniform(0.2,6)]])
    r=minimize(val,x0,method='Powell',options=dict(maxiter=20000,xtol=1e-4,ftol=1e-6)); res.append((-r.fun,r.x)); print(t,-r.fun,flush=True)
    b=max(res,key=lambda v:v[0]); np.save(f"p3_{what}_{M}_{n}_{seed}.npy",b[1])
print("best",b[0])
