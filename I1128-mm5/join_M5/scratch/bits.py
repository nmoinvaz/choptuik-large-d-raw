import json, sys, time
sys.path.insert(0, "solver/factored_s")
import join2_mp as jm, join2_band as jb
from gmpy2 import mpfr
d = json.load(open("/Users/nathan/Source/out-1128m/raw/I1128-band-sprite/m5f_120_D120_M5_xl0.7.json"))
ref = None
for bits in (420, 260, 180):
    jm.setprec(bits)
    import numpy as np
    J = jm.Join(d["D"], 5, xl="0.7", ks=d["ks"], K=d["K"], a=0)
    z = np.array([mpfr(x) for x in d["z"]], dtype=object)
    t = time.time(); F, _ = J.rows(z, jac=False); tf = time.time() - t
    t = time.time(); _, Jac = J.rows(z); tj = time.time() - t
    F = [str(x) for x in F]; Jv = [str(x) for x in Jac.ravel()]
    if ref is None:
        ref = F, Jv
    jm.setprec(420)
    dF = max(abs(mpfr(a) - mpfr(b)) for a, b in zip(F, ref[0]))
    dJ = max(abs(mpfr(a) - mpfr(b)) / (abs(mpfr(b)) + 1) for a, b in zip(Jv, ref[1]))
    print("bits %d: F %.2f s, J %.2f s, |F - F420| %.2e, rel J %.2e" % (bits, tf, tj, dF, dJ), flush=True)
