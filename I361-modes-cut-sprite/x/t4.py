import sys,os,math,time
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv"))
sys.argv=["mode_cut.py"]
import numpy as np
import mode_cut as mc
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80; K=200
Cm,Dm,s=mc.head_matrices(ms,F,J,121)
C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); R=mc.Resolvent(M,r); n=len(D); nh=J+1
e=np.zeros(n,complex); e[nh+J]=1; g=e.copy()
gt=R.Q.conj().T@e; g1,g2=gt[:R.sd],gt[R.sd:]
x=g.copy(); y=g2.copy()
for k in range(0,40,3):
    print(k,"|M^k e|",f"{np.linalg.norm(np.linalg.matrix_power(M,k)@e):.2e}", "|T22^k g2|",f"{np.linalg.norm(np.linalg.matrix_power(R.T22,k)@g2):.2e}", "|T12 T22^k g2|",f"{np.linalg.norm(R.T12@np.linalg.matrix_power(R.T22,k)@g2):.2e}")
print("|g1|",np.linalg.norm(g1))
