import sys
sys.argv=["b5_bounds.py"]
sys.path.insert(0,"/home/sprite/w366j/solver/proof")
import b5_bounds as B
from flint import arb
for E in (50,45):
    for r in ("1e6",):
        try:
            o = B.run(kappa=0.3, Z=0.0085, box=("2e-6","1e-6"), n0exp=float(E), rhoW=arb(r), verbose=False)
            print("E",E,"rhoW",r,"ok",o.get("ok"),"Lambda",o.get("Lambda", o.get("lam")), {k:v for k,v in o.items() if k in("ok","Lambda","lam","norm")})
        except Exception as ex:
            print("E",E,"rhoW",r,"EXC",type(ex).__name__,ex)
