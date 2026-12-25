import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc
ms,mt=mc.import_modules(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]; r=math.exp(-0.1*math.pi/om)
J=80;K=400;Cm,Dm,s=mc.head_matrices(ms,F,J,121); C,D,M,P=mc.head_data(ms,F,Cm,Dm,J,121,J,121,K); R=mc.Resolvent(M,r); n=len(D); nh=J+1
zs=r*np.exp(2j*np.pi*np.arange(128)/128)
# true R11 sup
R11t=max(np.linalg.norm(np.linalg.inv(z*np.eye(R.sd)-R.T11),2) for z in zs); print("R11 bound",R.R11,"true",R11t,"|T12|",R.t12,"R22 bound",R.R22)
R22t=max(np.linalg.norm(np.linalg.inv(z*np.eye(n-R.sd)-R.T22),2) for z in zs[::8]); print("R22 true (16 z)",R22t)
X=np.eye(n,dtype=complex)
cb=R.apply(X)
Rz=[np.linalg.inv(z*np.eye(n)-M) for z in zs[::8]]
tr=np.max([np.linalg.norm(A,axis=0) for A in Rz],axis=0)
for i in (0,3,10,20,40,60,80,nh+0,nh+10,nh+40):
    print(i,f"bound {cb[i]:.2e} true {tr[i]:.2e} ratio {cb[i]/tr[i]:.1e}")
print("fro bound",np.sqrt((cb**2).sum()),"fro true cols",np.sqrt((tr**2).sum()),"2norm true",max(np.linalg.norm(A,2) for A in Rz))
