import sys, json, time; sys.path.insert(0,'.')
import mpmath as mp
from mylib import *
mp.mp.dps=130
r=mp.mpf("1.079404393314556919795892437350991368813")
NTs=int(sys.argv[1]); NT0=int(sys.argv[2])
t=time.time()
m=series_qt(r,NTs)
print("slow done",time.time()-t,flush=True)
m0=series_pt(r,NT0)
print("p0 done",time.time()-t,flush=True)
def dump(A): return [[mp.nstr(x,80) for x in row] for row in A]
json.dump(dict(r=mp.nstr(r,50),NTs=NTs,NT0=NT0,
   xeq=[mp.nstr(x,80) for x in m['xeq']],mu=mp.nstr(m['mu'],80),lf=mp.nstr(m['lf'],80),J=[[mp.nstr(m['J'][i,j],80) for j in range(2)] for i in range(2)],A=dump(m['A']),
   xeq0=[mp.nstr(x,80) for x in m0['xeq']],mu0=mp.nstr(m0['mu'],80),J0=[[mp.nstr(m0['J'][i,j],80) for j in range(2)] for i in range(2)],A0=dump(m0['A'])),
   open('REVIEW_OUT/runs/my_series_rc.json','w'))
print("saved",time.time()-t)
