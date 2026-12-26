import sys, time, math
H="/home/sprite/wballrev/solver/inner_conv"
sys.argv=["mode_cut.py","--abs=1.37e-20","--q=0.8","--tailmult=2e4","--kappa=1e-4","--JM=128","--NUc=90","--nth=1280","--sigmas=0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6"]
sys.path.insert(0,H)
import numpy as np
import mode_cut as mc
ms, mt = mc.import_modules(); t0=time.time()
rho, om, F, MF, JF = mt.load("/home/sprite/in361b/centre_36_m131.json"); ysum=np.abs(F["Y"]).sum(1); mc.patch_hypotheses(mt, ysum)
n=mt.JE+1; tot,Ym,sto = mt.sequences(F,MF,JF,rho,0.0,n)[0:3]
e1=mt.entries(tot,rho,mt.JM); e0=mt.entries(sto,rho,mt.JM)
slk=mt.block_matrix(*[np.maximum(x-y,0) for x,y in zip(e1,e0)], mt.JM+1)
print("float slack matrix 2-norm", np.linalg.norm(slk,2), "/om", np.linalg.norm(slk,2)/om, "nonzero entries", (slk>0).sum(), "of", slk.size, time.time()-t0)
np.savez("/home/sprite/outballrev/scratch/slk_float.npz", slk=slk, tot_Y=tot["Y"], tot_c=tot["c"], tot_W=tot["W"], tot_G=tot["G"], tot_Z=tot["Z"], sto_Y=sto["Y"], sto_c=sto["c"], sto_W=sto["W"], sto_G=sto["G"], sto_Z=sto["Z"], rho=rho, om=om)
# the slack sequences themselves
dl=mt.slack_series(tot["Y"], dict(c=sto["c"], Z=sto["Z"]), rho)
print("slack Y per power (first 5, 60, 128):", dl["Y"][[0,1,2,5,60,128]], "stored Y:", sto["Y"][[0,1,2,5,60,128]])
print("e1-e0 max", max(np.max(x-y) for x,y in zip(e1,e0)), "min", min(np.min(x-y) for x,y in zip(e1,e0)))
DL = dl
np.savez("/home/sprite/outballrev/scratch/slk_dl.npz", **{"dl_"+k: DL[k] for k in DL})
