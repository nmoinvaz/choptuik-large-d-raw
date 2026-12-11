import json, importlib.util
spec=importlib.util.spec_from_file_location("enc","REVIEW_CHECKOUT/solver/proof/implosion_r_enclose.py")
enc=importlib.util.module_from_spec(spec); spec.loader.exec_module(enc)
from flint import arb, ctx
from fractions import Fraction
ctx.prec=1024
cen=json.load(open('REVIEW_OUT/runs/centre.json'))
model=enc.Model(); rc=arb(cen['r']).mid(); w=arb("1e-14")
X=enc.D(arb(rc,w),1)
m1=enc.side_s(model,X,5,enc.ar(Fraction(28,5)),enc.ar(100),bounds=False)
m0=enc.side_0(model,X,5,enc.ar(Fraction("0.036")),enc.ar(1),bounds=False)
for nm,m in (("P_s",m1),("P_0",m0)):
    r=[m.res0[0].v,m.res0[1].v]; d=[m.res0[0].d,m.res0[1].d]
    print(nm,"F(x_eq(r)) over the whole box:",[x.str(3) for x in r],"contains 0:",[bool(x.contains(0)) for x in r],"; d/dr:",[x.str(3) for x in d],[bool(x.contains(0)) for x in d])
    mu,nu=m.mu.v,m.nu.v
    print("   mu",mu.str(8),"nu",nu.str(8),"0<mu<nu certain:",bool(mu>0) and bool(nu>mu))
