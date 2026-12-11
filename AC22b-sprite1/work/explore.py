import sys, csv
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
fn=sys.argv[1]; c=mp.mpf(sys.argv[2]); K=int(sys.argv[3]); scale=float(sys.argv[4]); Lmax=int(sys.argv[5]); depth=int(sys.argv[6])
rows=list(csv.reader(open(fn)))[1:]
b=[mp.mpf(r[1]) for r in rows][:K]
cs=[b[k]*mp.mpf(scale)**k for k in range(len(b))]
pts=sing.da_family(cs,Lmax=Lmax,depth=depth,rmax=4)
nap=len(set((p[2],p[3],p[4]) for p in pts))
print('approximants',nap,'zeros',len(pts))
# greedy clusters by support
used=set(); out=[]
cand=sorted(pts,key=lambda t:abs(t[0]))
import itertools
seeds=cand[::3]
best=[]
for p in seeds:
    mem={}
    for q in pts:
        if abs(q[0]-p[0])<0.03*abs(p[0]):
            key=(q[2],q[3],q[4])
            if key not in mem or abs(q[0]-p[0])<abs(mem[key][0]-p[0]): mem[key]=q
    best.append((len(mem),p,mem))
best.sort(key=lambda t:-t[0])
seen=[]
for n,p,mem in best:
    s=p[0]*scale
    if any(abs(s-t)<0.05*abs(s) for t in seen): continue
    seen.append(s)
    es=sorted(mp.re(m[1]) for m in mem.values()); ss=sorted([m[0]*scale for m in mem.values()],key=lambda t:mp.re(t))
    print('support %3d/%d  u = %s (rel to c) -> u=%s |u|=%s  e_med %s  e_iqr %s..%s'%(n,nap,mp.nstr(ss[len(ss)//2],6),mp.nstr(c+ss[len(ss)//2],6),mp.nstr(abs(c+ss[len(ss)//2]),5),mp.nstr(es[len(es)//2],4),mp.nstr(es[len(es)//10],3),mp.nstr(es[9*len(es)//10],3)))
    if len(seen)>=10: break
