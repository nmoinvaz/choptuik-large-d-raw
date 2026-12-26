import sys, time, math, numpy as np
from flint import arb, ctx
ctx.prec=200
d=np.load("/home/sprite/outballrev/scratch/slk_float.npz"); rho=float(d["rho"]); om=float(d["om"]); slk=d["slk"]
JM=128; nb=JM+1; INF=1+1e-12
def A(x): return [arb(float(v)) for v in x]
def entries_exact(S):
    Y,c,W,G=[A(S[k][:nb+2]) for k in ("Y","c","W","G")]; r=arb(rho)
    s=[(arb(2*(j+1))/r).sqrt() for j in range(nb+2)]
    B00=np.empty((nb+1,nb+1),dtype=object); B01=np.empty((nb+1,nb+1),dtype=object); B10=np.empty((nb+1,nb+2),dtype=object)
    z=arb(0)
    B00[:]=z; B01[:]=z; B10[:]=z
    for j in range(nb+1):
        for dd in range(j):
            acc=arb(0)
            for a in range(dd+1): acc+= r/(2*(j-a))*G[a]*Y[dd-a]
            B00[j,j-1-dd]=acc
        for jp in range(j+1):
            B01[j,jp]=c[j-jp]*s[jp]
            acc=c[j+1-jp]
            for a in range(j-jp+1): acc+= r/(2*(j+1-a))*W[a]*Y[j-jp-a]
            B10[j,jp]=s[j]*acc
        B10[j,j+1]=s[j]*c[0]
    return B00,B01,B10
t=time.time()
tot={k:d["tot_"+k] for k in "YcWGZ"}; sto={k:d["sto_"+k] for k in "YcWGZ"}
e1=entries_exact(tot); e0=entries_exact(sto)
print("exact entries", time.time()-t)
ex=[np.array([[float((x-y).upper())*INF for x,y in zip(r1,r0)] for r1,r0 in zip(a,b)]) for a,b in zip(e1,e0)]
def blk(B00,B01,B10,n):
    M=np.zeros((2*n,2*n)); M[:n,:n]=B00[:n,:n]; M[:n,n:]=B01[:n,:n]; M[n:,:n]=B10[:n,:n]; return M
slx=blk(*ex,nb)
print("exact slack 2-norm", np.linalg.norm(slx,2), "float", np.linalg.norm(slk,2))
low=slx>slk*(1+1e-6)
print("entries where float slack is below the exact one:", low.sum(), "of", (slx>0).sum(), "; largest exact entry there", slx[low].max() if low.any() else 0)
print("float-zero entries with exact>0:", ((slk==0)&(slx>0)).sum(), "max exact there", slx[(slk==0)].max())
print("max exact", slx.max(), "max float", slk.max())
np.savez("/home/sprite/outballrev/scratch/slk_exact.npz", slx=slx)
