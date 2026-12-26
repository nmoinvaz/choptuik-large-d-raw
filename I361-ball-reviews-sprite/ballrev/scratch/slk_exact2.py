import sys, time, numpy as np
sys.argv=["x"]
exec(open("/home/sprite/outballrev/scratch/slk_exact.py").read().split("t=time.time()")[0])
dd=np.load("/home/sprite/outballrev/scratch/slk_dl.npz")
sto={k:d["sto_"+k] for k in "YcWGZ"}
def addin(S,Dl): return {k:np.array([float(x) for x in S[k]]) for k in S}, {k:Dl["dl_"+k] for k in S}
# arb sums: base + dl exactly
def Aexact(S,Dl=None):
    out={}
    for k in "YcWG": 
        out[k]=[arb(float(v))+(arb(float(Dl["dl_"+k][i])) if Dl is not None else 0) for i,v in enumerate(S[k][:nb+2])]
    return out
def entries_arb(Sa):
    Y,c,W,G=Sa["Y"],Sa["c"],Sa["W"],Sa["G"]; r=arb(rho); s=[(arb(2*(j+1))/r).sqrt() for j in range(nb+2)]
    B00=np.empty((nb+1,nb+1),dtype=object); B01=np.empty((nb+1,nb+1),dtype=object); B10=np.empty((nb+1,nb+2),dtype=object); z=arb(0); B00[:]=z; B01[:]=z; B10[:]=z
    for j in range(nb+1):
        for dd_ in range(j):
            acc=arb(0)
            for a in range(dd_+1): acc+= r/(2*(j-a))*G[a]*Y[dd_-a]
            B00[j,j-1-dd_]=acc
        for jp in range(j+1):
            B01[j,jp]=c[j-jp]*s[jp]; acc=c[j+1-jp]
            for a in range(j-jp+1): acc+= r/(2*(j+1-a))*W[a]*Y[j-jp-a]
            B10[j,jp]=s[j]*acc
        B10[j,j+1]=s[j]*c[0]
    return B00,B01,B10
def blk(B00,B01,B10,n):
    M=np.zeros((2*n,2*n)); M[:n,:n]=B00[:n,:n]; M[:n,n:]=B01[:n,:n]; M[n:,:n]=B10[:n,:n]; return M
base=entries_arb(Aexact(sto)); plus=entries_arb(Aexact(sto,dd))
ex=[np.array([[float((x-y).upper())*INF for x,y in zip(r1,r0)] for r1,r0 in zip(a,b)]) for a,b in zip(plus,base)]
slx=blk(*ex,nb); np.savez("/home/sprite/outballrev/scratch/slk_intended.npz", slx=slx)
print("intended slack 2-norm", np.linalg.norm(slx,2), "program's", np.linalg.norm(slk,2))
ix=np.arange(0,20); ixx=np.concatenate([ix, nb+ix])
print("low-power block (layers<20): intended max", slx[np.ix_(ixx,ixx)].max(), "program's max", slk[np.ix_(ixx,ixx)].max())
