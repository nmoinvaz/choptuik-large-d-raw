import sys, time
sys.path.insert(0, '/home/sprite/w364w/solver/proof')
import lemma6_sector_M as LS
import fixed_point_M as FPM
from flint import arb, acb, ctx
t=time.time()
o = LS.lemma_S_M(3, "0.110", 12, box="0", verbose=True)
print("N", o["N"], "k", o["k"], "rho", o["rho"].str(10), "lip", o["lip"].str(8), "ok", o["ok"], time.time()-t)
print(o["comps"]); print([float(w) for w in o["wts"]])
print("kmins", o["kmins"])
print("R", o["R"].str(8), "a_eff", o["a_eff"].str(8))
