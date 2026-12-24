import os, sys, time, json
sys.path.insert(0, "/Users/nathan/Source/choptuik-1128d/solver/proof")
import certify_M as CM
import certify_M_sys as CS
from flint import arb, acb, ctx
box = {3: "A_M_box_M3_1e-10.json", 5: "A_M_box_M5_1e-13.json"}
for M, J in ((3, 200), (5, 160)):
    ps = json.load(open(os.path.join(CM.DATA, box[M])))["p"]
    ctx.prec = 768
    p = [arb(arb(x).mid()) for x in ps]
    w = CS.W0() * p[1]
    Fh = CS.profile([acb(x) for x in p], M, acb(1))
    t = time.time()
    d, s, g = CS.series_generic_M(Fh, acb(w), J, M)
    odd, even = CS.harmonics(M)
    mags = [max(float(abs(d[j][m]).mid().log().mid()) if float(abs(d[j][m]).mid()) > 0 else -9e9 for m in odd) for j in range(J)]
    print("M", M, "sec", time.time() - t)
    for j in range(10, J, 10):
        print(" j", j, "ln|d_j|", round(mags[j], 2), "root", round(2.718281828 ** (mags[j] / j), 3),
              "ratio/j", round(2.718281828 ** ((mags[j] - mags[j - 10]) / 10) / j, 3))
