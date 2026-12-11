import sys, csv
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
fn=sys.argv[1]; c=mp.mpf(sys.argv[2]); K=int(sys.argv[3]); scale=float(sys.argv[4]); Lmin=int(sys.argv[5]); Lmax=int(sys.argv[6]); depth=int(sys.argv[7])
rows=list(csv.reader(open(fn)))[1:]
b=[mp.mpf(r[1]) for r in rows][:K]
cs=[b[k]*mp.mpf(scale)**k for k in range(len(b))]
pts=sing.da_family(cs,Lmax=Lmax,depth=depth,rmax=4,Lmin=Lmin)
nap=len(set((p[2],p[3],p[4]) for p in pts))
# seed: zeros with Im(c+s)>0 and Re(c+s)<0 and |c+s|<0.13 ; gather those with |e|<4
up=[p for p in pts if mp.im(p[0])>0 and mp.re(c+p[0]*scale)<0 and abs(c+p[0]*scale)<0.13 and abs(mp.re(p[1]))<4]
print('K',K,'L',Lmin,Lmax,'approximants',nap,'zeros',len(pts),'upper-left zeros with |e|<4:',len(up))
import collections
u=sorted([c+p[0]*scale for p in up],key=lambda t:mp.arg(t))
def q(vals,f): 
    vals=sorted(vals); return vals[int(f*(len(vals)-1))]
for name,f in (('Re',mp.re),('Im',mp.im),('|u|',abs),('arg deg',lambda t:mp.arg(t)*180/mp.pi)):
    v=[f(t) for t in u]
    print('  %-8s 10%%: %s  25%%: %s  50%%: %s  75%%: %s  90%%: %s'%(name,mp.nstr(q(v,0.1),5),mp.nstr(q(v,0.25),5),mp.nstr(q(v,0.5),5),mp.nstr(q(v,0.75),5),mp.nstr(q(v,0.9),5)))
e=[mp.re(p[1]) for p in up]
print('  exponent 10%%: %s 25%%: %s 50%%: %s 75%%: %s 90%%: %s'%tuple(mp.nstr(q(e,f),4) for f in (0.1,0.25,0.5,0.75,0.9)))
