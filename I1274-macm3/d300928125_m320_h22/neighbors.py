import mpmath as mp
mp.mp.dps=30
rows=[("W40 macm3","3.00965625","0.11141968008151886963"),("W43 dh170","3.0095625","0.1112223211547194507"),
("W47 dh170","3.0094375","0.11095768338051023301"),("W52 macm3","3.00928125","0.11062443640842524368"),
("W61 win2","3.009","0.1100175099352940874"),("W66r mm5","3.00884375","0.10967626187422281304")]
lam=mp.mpf("9.0395940758333139599")
print("1/lam", mp.nstr(1/lam,22), "log gamma 0.11062443640842524368")
D=[mp.mpf(r[1]) for r in rows]; G=[mp.mpf(r[2]) for r in rows]
for i in range(len(rows)-1):
    print(rows[i][0],"->",rows[i+1][0],"dD %s dgamma %s slope %s"%(mp.nstr(D[i+1]-D[i],6),mp.nstr(G[i+1]-G[i],8),mp.nstr((G[i+1]-G[i])/(D[i+1]-D[i]),8)))
def lag(xs,ys,x):
    s=0
    for i in range(len(xs)):
        t=ys[i]
        for j in range(len(xs)):
            if j!=i: t*= (x-xs[j])/(xs[i]-xs[j])
        s+=t
    return s
idx=[1,2,4,5]
p=lag([D[i] for i in idx],[G[i] for i in idx],D[3])
print("cubic through W43,W47,W61,W66r at W52:",mp.nstr(p,14),"W52 minus it:",mp.nstr(G[3]-p,4))
idx=[2,4]
p2=lag([D[i] for i in idx],[G[i] for i in idx],D[3]); print("linear W47-W61 at W52:",mp.nstr(p2,14),"W52 minus it:",mp.nstr(G[3]-p2,4))
idx=[0,1,3,4]; p3=lag([D[i] for i in idx],[G[i] for i in idx],D[2]); print("leave-out, cubic through W40,W43,W52,W61 at W47:",mp.nstr(p3,14),"W47 minus it:",mp.nstr(G[2]-p3,4))
