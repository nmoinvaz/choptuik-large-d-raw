import sys, time, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
m = E.BGP("-1/18")
for eps in (0.05, 0.02, 0.007):
    prec = int(math.pi/eps/math.log(2)) + 120
    t=time.time()
    G, info = E.shoot(m, eps, 1, prec, detail=True)
    print(eps, "prec", prec, G.str(8), "ratio to exp(-pi/eps)", float(G.mid()*arb(math.pi/eps).neg().exp()**-1 if False else 0), {k: v for k, v in info.items() if k not in ('state',)}, round(time.time()-t,2), "s")
    ctx.prec=prec
    print("   log10|G| =", float((abs(G).log())/math.log(10)), " -pi/eps/ln10 =", -math.pi/eps/math.log(10), "rad", G.rad().str(3))
