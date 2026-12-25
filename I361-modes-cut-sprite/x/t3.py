import sys,os,math,time
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv"))
sys.argv=["mode_cut.py"]
import numpy as np
import mode_cut as mc
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80; K=400
Cm,Dm,s=mc.head_matrices(ms,F,J,121)
C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); R=mc.Resolvent(M,r); n=len(D); nh=J+1
t=time.time(); nb=R.norm_bound(); print("norm_bound",nb,"Rnorm(factors)",R.Rnorm,time.time()-t)
zs=r*np.exp(2j*np.pi*np.arange(64)/64)
Psi=np.eye(n,dtype=complex)
L=np.concatenate([np.arange(nh-8,nh),nh+np.arange(nh-8,nh)])
for k in range(K-1,-1,-1):
    if k in (K-1,K-2,K-10,K-40,K-100,K//2,K//4):
        X=Psi[:,L]; cb=R.apply(X)
        dir_=np.array([max(np.linalg.norm(np.linalg.solve(z*np.eye(n)-M,X[:,c])) for z in zs) for c in range(X.shape[1])])
        print(k,"bound/direct for columns (k_J, h_J, k_J-1):",[f"{cb[i]:.2e}/{dir_[i]:.2e}" for i in (15,7,14)])
    Psi=Psi@P[k]
