import csv,sys
from mpmath import mp,mpf
mp.dps=40
R=list(csv.DictReader(open(sys.argv[1]))); f=lambda r:(mpf(r["mu"]),mp.sqrt(mpf(r["D"])-3),mpf(r["Delta"]))
P=sorted([(f(r),mpf(r["deps_dDelta"]) if r["deps_dDelta"] else None) for r in R if r["M"]=="128"],key=lambda p:p[0][0])
def d(x,X,Y):
    # value and slope of the polynomial through the points
    c=list(Y); n=len(X)
    for j in range(1,n):
        for i in range(n-1,j-1,-1): c[i]=(c[i]-c[i-1])/(X[i]-X[i-j])
    v,s=c[-1],mpf(0)
    for i in range(n-2,-1,-1): u=x-X[i]; v,s=v*u+c[i],s*u+v
    return v,s
last=None
print("Delta      g M192       g M128-M192 (9, 11 points)      change of g from the row before   |dg|/change")
for r in R:
    if r["M"]!="192" or not r["deps_dDelta"]: continue
    mu,e,D=f(r); g=-mpf(r["deps_dDelta"]); o=[]
    for n in (9,11):
        q=sorted(P,key=lambda p:abs(p[0][0]-mu))[:n]; X=[p[0][0] for p in q]
        o.append(-d(mu,X,[p[0][1] for p in q])[1]/d(mu,X,[p[0][2] for p in q])[1]-g)
    ex=[-p[1]-g for p in P if p[1] is not None and abs(p[0][0]-mu)<mpf("1e-12")]
    ch=g-last if last else None; last=g
    print(mp.nstr(D,8),mp.nstr(g,9),*[mp.nstr(x,3) for x in o],"exact",mp.nstr(ex[0],3) if ex else "-",mp.nstr(ch,4) if ch else "-",mp.nstr(abs(o[0]/ch),2) if ch else "-")
