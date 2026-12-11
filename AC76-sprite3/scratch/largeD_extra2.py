import sys, json; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S, nlw_largeD as L
rows=L.load('/home/sprite/outac76/raw/largeD_roots.jsonl')
print('f*(rho)/f*(0) * (1+3 rho^2/(d-4))^2 - 1, times d^2  (U^2 profile = 1/(d-4+3rho^2)^2):')
for r in rows:
    d=r['d']
    if d not in (20,50,100,200,400): continue
    N,dps=L.resolution(d,1); mp.mp.dps=dps
    pr=S.Prob(mp.mpf(d),0,1,N); lam=mp.mpf(r['lam'])
    y0,_,_,_=pr.parts(lam)
    a=(mp.mpf(d)-1)/3; c=(mp.mpf(d)-4)/3
    def f0(rho):
        x=a*rho**2/(c+rho**2); v,_=S.horner(y0,x); return (a-x)**((lam+1)/2)*v
    out=[]
    for rho in ('0.5','1.0'):
        rho=mp.mpf(rho)
        out.append(mp.nstr(mp.re(f0(rho)/f0(mp.mpf(0))*(1+3*rho**2/(d-4))**2-1)*d**2,6))
    print('  d=%3d  rho=0.5: %s   rho=1: %s'%(d,out[0],out[1]))
