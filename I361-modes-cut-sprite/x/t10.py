import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80;K=400;Cm,Dm,s=mc.head_matrices(ms,F,J,121); C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); R=mc.Resolvent(M,r)
Y=R.T12.copy(); acc=0; 
for k in range(1,120):
    acc+=np.linalg.norm(Y,2)/r**k; Y=Y@R.T22
    if k%12==0: print(k,f"|T12 T22^k|/r^k {np.linalg.norm(Y,2)/r**k:.2e} acc {acc:.2e}")
tail=np.linalg.norm(Y,2)/r**119*R.R22
S12=acc+tail; print("S12",S12,"vs t12*R22",R.t12*R.R22,"|R| bound",R.R11*(1+S12)+R.R22)
