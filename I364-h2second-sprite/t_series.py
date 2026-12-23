import sys, time
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
from flint import acb, ctx
t=time.time()
S=J.build_series("0")
print("series", time.time()-t, S["N"], S["k"], float(S["rho"]))
dp=J.derived_polys(S)
print("derived ok", time.time()-t)
z=acb(0.005)*acb(0.5,0.8)
for mu in J.ODD:
    print(mu, dp["Q0p"][mu](z).str(10), dp["Phit"][mu](z).str(10))
S2=J.build_series("1e-9",centre=S["centre"])
dp2=J.derived_polys(S2)
print("box derived ok", time.time()-t)
print(dp2["Q0p"][1](z).str(10))
