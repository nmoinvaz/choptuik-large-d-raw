import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib1204 as L, planted as PL

Ds = [3.2, 3.15, 3.1, 3.075, 3.05, 3.045]
Ms = [192, 256, 320, 320, 384, 384]
form = sys.argv[1]
Pu = PL.pulses(Ds, Ms, form=form)
for name in L.FIELDS:
    meas, pairs = L.chain(Pu, Ds, name, "fwhm")
    print(name, "h", ["%.4g" % m["h"] for m in meas], "xpk", ["%.4f" % m["x_pk"] for m in meas], "thpk", ["%.3f" % m["th_pk"] for m in meas])
    print("   wx", ["%.4g" % m["w_x"] for m in meas], "wth", ["%.4g" % m["w_th"] for m in meas], "open", [m["open"] for m in meas])
    print("   r_R", ["%.2e" % p.get("rR", float("nan")) for p in pairs], "valid", [p["valid"] for p in pairs])
    print("   outcome", L.outcome(pairs))
    lw = L.laws(Ds, meas)
    print("   slopes", {k: (None if v is None else round(v["s"], 4)) for k, v in lw.items()})
