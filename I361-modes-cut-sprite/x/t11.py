import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc, scipy.linalg as sl
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80;K=400;Cm,Dm,s=mc.head_matrices(ms,F,J,121); C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); R=mc.Resolvent(M,r)
X=sl.solve_sylvester(R.T11,-R.T22,R.T12); print("|X|",np.linalg.norm(X,2),"resid",np.linalg.norm(R.T11@X-X@R.T22-R.T12)/np.linalg.norm(R.T12))
w,V=np.linalg.eig(R.T11); Vi=np.linalg.inv(V); dist=np.abs(w)-r
t1=sum(np.linalg.norm(V[:,i])*np.linalg.norm(Vi[i]@X)/dist[i] for i in range(len(w))); print("R11 X bound",t1)
Y=X.copy(); acc=0
for k in range(1,150):
    acc+=np.linalg.norm(Y,2)/r**k; Y=Y@R.T22
tail=np.linalg.norm(Y,2)/r**149*R.R22; print("S2 = |X R22|",acc+tail,"R22",R.R22,"R11",R.R11)
print("|R| bound",R.R11+t1+acc+tail+R.R22)
