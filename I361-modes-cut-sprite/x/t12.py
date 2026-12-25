import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc
ms,mt=mc.import_modules()
for nm in ("centre_sol1_inf130.json","centre_36_m131.json"):
    F=ms.fld(os.path.expanduser("~/in361b/"+nm)); y=np.abs(F["Y"]).sum(1); print(nm,F["rho"],F["om"])
    print(" sums at 0,10,20,40,60,100,130:",[f"{y[j]:.1e}" for j in (0,10,20,40,60,100,130)]," ratio 60->130:",(y[130]/y[60])**(1/70)," ratio 100->130",(y[130]/y[100])**(1/30))
