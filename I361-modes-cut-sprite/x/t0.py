import sys,time,os
sys.argv=["mode_second.py","","none","--direct"]
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv"))
import numpy as np
import mode_second as ms
t=time.time(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); print("fld",time.time()-t, F["rho"],F["om"])
print(np.abs(F["Y"]).sum(1)[[0,10,50,100,129,130]], ms.JF, ms.MF)
t=time.time(); L=ms.lam_nu(F,60,90); print("lam_nu 60,90",time.time()-t, L.shape)
# harmonic content of Y_j
Y=F["Y"]; 
for j in (0,20,60,100,130):
    a=np.abs(Y[j]); idx=np.nonzero(a>1e-18*a.max())[0]; print(j, idx.min()-ms.MF, idx.max()-ms.MF)
