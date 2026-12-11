import sys
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
ctx.prec = 320
for nm, model, eps in (("bgp", E.BGP("-1/18"), E.A("0.3")), ("normal", E.Normal(), E.A("0.4")), ("red", E.Reduced("-1/18"), arb(0))):
    ser = model.series(eps, 160)
    for a in ser:
        print(nm, len(a), [a[k].str(4) for k in (2,3,150,158,159,160)], [bool(a[k] != 0) for k in (150, 158, 159)])
