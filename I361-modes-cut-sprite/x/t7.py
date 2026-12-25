import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
prof=np.load(sys.argv_cache if hasattr(sys,"argv_cache") else os.path.expanduser("~/out361ehh/cache/t2_new_80.npz")); J=80; K=400; N=121
Cm,Dm,s=mc.head_matrices(ms,F,J,121); C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K)
pj=mc.profile_of(prof,J,[N]); n=len(D); nh=J+1; h=math.pi/K
R=mc.Resolvent(M,r); Wm=mc.majorant(C,D,om,h); Bd=pj["bd"][N]; SL=pj["sl"]
print("nd",pj["nd"][N],"slk",pj["slk"],"I0J",pj["I0J"],"I0",pj["I0"])
rows=np.zeros((K+1,n)); Ph=np.eye(n,dtype=complex); rows[0]=1
for k in range(K): Ph=P[k]@Ph; rows[k+1]=np.linalg.norm(Ph,axis=1)
Psi=np.eye(n,dtype=complex)
lay=np.concatenate([np.arange(nh),np.arange(nh)])
for k in (K-1,K-20,K-60,K//2,K//4,5):
    Psi=np.eye(n,dtype=complex)
    for kk in range(K-1,k,-1): Psi=Psi@P[kk]
    cb=R.apply(Psi); c=cb@Wm; rk=Wm@rows[k]
    T=c[:,None]*Bd*rk[None,:]
    # contributions by layer of i (row of Bd, col of Psi) and j
    byi=np.array([T[lay==l].sum() for l in range(nh)]); 
    print(f"k={k}: total(rho only) {T.sum()*h:.2e}; by i-layer top: ", [(int(l),f"{byi[l]*h:.1e}") for l in np.argsort(byi)[::-1][:4]], " c max/low/high", f"{c.max():.1e} {c[lay<30].max():.1e} {c[lay>=60].max():.1e}", " Bd low-low max", f"{Bd[np.ix_(lay<30,lay<30)].max():.1e}")
    for eta in (pj["I0J"]*0+0,):
        pass
