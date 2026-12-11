import sys, json
sys.argv=['x']; sys.path.insert(0,'CHECKOUT/solver/proof')
import implosion_r_enclose as m
from flint import ctx, arb
from fractions import Fraction
ctx.prec=1024
cen=json.load(open('SPRITE_OUT/runs/orig_centre.json'))
class A: pass
a=A(); a.u_m="28/5"; a.nt_s=600; a.nt_0=500; a.theta_s="100"; a.theta_0="1"; a.prec=1024
P=m.Par(a); model=m.Model(); rc=arb(cen["r"]).mid()
out={}
for tag,add in (("full",False),("skip_ztail",True)):
    if add: m.MUT.add("skip_ztail")
    ms=m.side_s(model,m.D(rc,1),600,abs(m.ar(P.u_m)),P.th_s,bounds=True)
    m0=m.side_0(model,m.D(rc,1),500,m.ar(Fraction(cen["rs"])),P.th_0,bounds=True)
    out[tag]=(ms.bounds["Enorm"],m0.bounds["Enorm"])
    print(tag,"E_norm P_s",out[tag][0].str(12,radius=False),"P_0",out[tag][1].str(12,radius=False))
print("(full - skip)/full  P_s:",((out["full"][0]-out["skip_ztail"][0])/out["full"][0]).str(5,radius=False)," P_0:",((out["full"][1]-out["skip_ztail"][1])/out["full"][1]).str(5,radius=False))
