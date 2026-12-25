import json,sys
from flint import arb,ctx
ctx.prec=200
B="/tmp/claude-501/n3/box4/"
orig=json.load(open(B+"mm5box3/poly.json")); reb=json.load(open(B+"in361box4/box3/poly.json"))
rec=json.load(open("/Users/nathan/Source/choptuik-large-d/solver/inner_conv/data/nk_box3.json"))
print("original w equals the certified record:", rec["w"]==orig["w"], "; rebuilt:", rec["w"]==reb["w"], len(orig["Y"]), len(reb["Y"]))
rho=arb(41)/1024
def Y(p,k):
    d={}
    for r in p["Y"][k]:
        j,m=r[0],r[1]; re=arb(r[2])+arb(r[4]) if len(r)==6 else None; im=arb(r[3])+arb(r[5]); d[j,m]=(re,im)
    return d
print("row:", orig["Y"][0][0])
tot=arb(0)
if len(sys.argv)>1: orig["w"][0]=str(arb(orig["w"][0])+arb("1e-9")).split(" ")[0].strip("[")
dw=sum((abs(arb(a)-arb(b)) for a,b in zip(orig["w"],reb["w"])),arb(0))
for k in range(len(orig["Y"])):
    a,b=Y(orig,k),Y(reb,k)
    for q in set(a)|set(b):
        z=(arb(0),arb(0)); u,v=a.get(q,z),b.get(q,z); re,im=u[0]-v[0],u[1]-v[1]
        tot+=(re*re+im*im).sqrt()*rho**q[0] if q[0] else (re*re+im*im).sqrt()
print("sup over the box of the distance: omega", float(dw.upper()), " fields (every |mu| in the file)", float(tot.upper()), " real f: at most", float((2*tot+dw).upper()))
