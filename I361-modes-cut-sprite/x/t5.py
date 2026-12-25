import sys,os,math,time
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv"))
sys.argv=["mode_cut.py","--q=0.7","--kappa=1e-4","--JM=128","--nth=1200"]
import numpy as np, warnings
import mode_cut as mc
ms,mt=mc.import_modules(); rho,om,F,MF,JF=mt.load(os.path.expanduser("~/in361b/centre_36_m131.json"))
n=mt.JE+1
for sg in (0.4,0.5,0.6,0.7,0.8,1.0):
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        tot=mt.sequences(F,MF,JF,rho,sg,n)[0]
    print(sg, {k:(np.isfinite(v).all(), f"{v[:200].max():.1e}") for k,v in tot.items()}, len(w))
