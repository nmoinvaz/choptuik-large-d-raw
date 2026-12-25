import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc, scipy.linalg as sl
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80;K=400;Cm,Dm,s=mc.head_matrices(ms,F,J,121); C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); n=len(D)
w,VL,VR=sl.eig(M,left=True,right=True); idx=np.where(np.abs(w)>r)[0]; print("outside",np.abs(w[idx]))
Pin=np.zeros((n,n),complex); tot=0
for i in idx:
    vl,vr=VL[:,i],VR[:,i]; c=np.linalg.norm(vl)*np.linalg.norm(vr)/abs(np.vdot(vl,vr)); Pi=np.outer(vr,vl.conj())/np.vdot(vl,vr); Pin+=w[i]*Pi; tot+=c/(abs(w[i])-r); print(i,w[i],f"cond {c:.2e}")
Min=M-Pin; X=np.eye(n,dtype=complex); acc=0
for k in range(1,200):
    acc+=np.linalg.norm(X,2)/r**k; X=Min@X; th=np.linalg.norm(X,2)/r**k
    if k%10==0 or th<0.5: print(k,f"|Min^k|/r^k {th:.2e} acc {acc:.2e}")
    if th<0.5 and k>=4: break
print("sum cond/dist",tot,"R_in",acc/(1-th),"total",tot+acc/(1-th))
