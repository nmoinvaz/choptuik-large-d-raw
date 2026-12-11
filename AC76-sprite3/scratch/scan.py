import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S
d=int(sys.argv[1]); N=int(sys.argv[2]); dps=int(sys.argv[3])
mp.mp.dps=dps
pr=S.Prob(mp.mpf(d),0,1,N)
grid=[mp.mpf('1.05')+mp.mpf(k)/50 for k in range(0,250)]
prev=None; roots=[]
for x in grid:
    e=pr.E(x); 
    assert abs(mp.im(e))<=abs(mp.re(e))*mp.mpf(10)**(-10) or mp.re(e)==0, 'E not real'
    sg=mp.sign(mp.re(e))
    if prev is not None and sg!=prev[1]: roots.append((mp.nstr(prev[0],5),mp.nstr(x,5)))
    prev=(x,sg)
print('d',d,'sign changes of E on (1.05,6.05) step 0.02:',roots)
