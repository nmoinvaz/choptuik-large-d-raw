import sys, time, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
m = E.BGP("-1/18")
eps=0.05
prec = int(math.pi/eps/math.log(2)) + 120
ctx.prec=prec
e=arb(eps)
K=int(prec*0.72/2)+40
ser=m.series(e,K)
a=ser[0]
print("prec",prec,"K",K,"rho",E.radius_series(ser))
print([ (k, a[k].str(5), float(a[k].rad())) for k in (2,10,50,100,K)])
s1=arb(E.radius_series(ser))*arb("0.25")
y0=[x.mid() for x in m.start(m.at(ser,s1))]
print([x.str(10) for x in y0])
Ntay=int(prec*0.62)+50
cs=m.taylor(y0,e,Ntay)
c=cs[0]
for j in (0,1,2,3,4,10,50,100,200,300,400,Ntay):
    print(j, c[j].str(5), float(c[j].rad()) if j<len(c) else None)
