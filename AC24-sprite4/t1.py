import sys, time
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
m = E.BGP("-1/18")
for eps in ("0.3", "0.2", "0.1"):
    t=time.time()
    G, info = E.shoot(m, eps, 1, 256, detail=True)
    print(eps, G.str(12), {k: v for k, v in info.items() if k != 'state'}, round(time.time()-t,2), "s")
    print("  u(x*)", info['state'][0].str(15), "u'", info['state'][1].str(5))
