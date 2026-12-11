import sys
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
ctx.prec = 256
m = E.BGP("-1/18")
eps = arb("0.3")
ser = m.series(eps, 132)
a = ser[0]
print([a[k].str(8) for k in (1,2,3,4,10,50,131)])
print("rho", E.radius_series(ser))
s1 = arb(E.radius_series(ser))*arb("0.25")
st = m.at(ser, s1)
print([x.str(15) for x in st])
y0 = [x.mid() for x in m.start(st)]
cs = m.taylor(y0, eps, 210)
c = cs[0]
print([c[k].str(8) for k in (0,1,2,3,4,5,10,50,100,200)])
print("rad y0", [float(x.rad()) for x in y0])
print("rad c", [float(c[k].rad()) for k in (0,1,4,10,50,100,200)])
h = E.step_size(cs, 256, 0.9)
print("h", h)
p = m.crit(cs)
print("p0", p[0].str(10), "ph", E.horner(p, arb(h)).str(10), float(E.horner(p, arb(h)).rad()))
st2 = m.state(cs, arb(h))
print([x.str(10) for x in st2])
