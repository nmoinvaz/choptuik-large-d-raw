import sys, numpy as np
sys.path.insert(0,'/home/sprite/w361k/solver/proof')
import route3_signed as RS, route3_open as RO, route3_late as RL
from flint import acb
tab=RO.Tab(sys.argv[1]); K=tab.K
x={m:tab.x[m][:60] for m in range(1,K-1,2)}
g,e,s=RL.true_tables(x,K,50,tab.wacb)
wd=0
for k in g:
    for i in range(1,50):
        d=RS.fl(g[k][i]-tab.g[k][i])/max(RS.fl(tab.g[k][i]),1e-300); wd=max(wd,d)
ws=0
for m in s:
    for l in range(0,50):
        d=RS.fl(s[m][l]-tab.s[m][l])/max(RS.fl(tab.s[m][l]),1e-300); ws=max(ws,d)
print('max rel diff recomputed g vs dump g',wd,'  s vs dump s',ws)
# majorant domination from x_1 alone, float
w=float(tab.w); M=RS.Maj(w,25); M.start()
worst=1e300
for nu in range(3,K+1,2):
    M.add_order(nu)
    for l in range(0,25):
        r=M.X[nu][l]/abs(complex(RS.fl(tab.x[nu][l]))) if False else M.X[nu][l]/RS.fl(tab.x[nu][l])
        worst=min(worst,r)
    print(nu,'min over l<25 of X_nu(l)/|x_nu,l| =',min(M.X[nu][l]/RS.fl(tab.x[nu][l]) for l in range(25)))
