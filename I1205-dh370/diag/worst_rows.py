import sys, csv
sys.path.insert(0,'/home/nathan/Source/choptuik-1205/hp')
import numpy as np
import delta_end as de
from flint import ctx, arb
ctx.prec=de.PREC
def resid(name, level, K):
    sd=de.SetData(name); y=sd.y_real(); lv=sd.levels[level]; i0=sd.starts[level]
    f=lv.fits(y[i0:]); ctx.prec=de.PREC
    u=f[K]["u"]
    rows=[]
    for r in csv.DictReader(open(de.CSV)):
        if r["kind"] not in de.SETKINDS[name]: continue
        D=float(r["D"])
        if name=="B" and r["kind"]=="dd" and D<30: continue
        rows.append((D,r["kind"],float(r["err"]),r["Delta"]))
    rows.sort(key=lambda x:x[0])
    out=[]
    for (D,kind,err,ds) in rows:
        x=-1/(arb(D)-2)
        val=sum((u[k,0]*x**k for k in range(K+1)),arb(0))
        out.append((float((arb(ds)-val)/err),D,kind,err))
    return f[K], out
for name,level,K in (("A",1,12),("B",2,18),("B",4,17)):
    fk,out=resid(name,level,K)
    print(f"set {name} level {level} K {K} chi2/dof {fk['chi2']/fk['dof']:.3g}")
    big=sorted(out,key=lambda t:-abs(t[0]))[:10]
    for z,D,kind,err in big: print(f"   z {z:12.4g} D {D:10.5g} kind {kind:9s} err {err:.2e}")
    # chi2 contributions by kind within the level's rows
    from collections import defaultdict
    c=defaultdict(float); n=defaultdict(int)
    for z,D,kind,err in out:
        if D>=de.LEVELS[name][level]: c[kind]+=z*z; n[kind]+=1
    print("   chi2 by kind in level:", {k:(n[k],float('%.3g'%c[k])) for k in c})
