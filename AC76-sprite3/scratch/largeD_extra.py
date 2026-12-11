import sys, json; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S, nlw_largeD as L
rows=L.load('/home/sprite/outac76/raw/largeD_roots.jsonl')
mp.mp.dps=120
ds=[r['d'] for r in rows]; ys=[mp.mpf(r['lam']) for r in rows]
# 1. eigenfunction f*(rho) / f*(0) at rho = 0.5, 1 against 1 + O(1/d)
print('eigenfunction f*(rho)/f*(0) - 1, times d:')
for d,y in list(zip(ds,ys)):
    if d not in (20,50,100,200,400): continue
    N,dps=L.resolution(d,1); mp.mp.dps=dps
    pr=S.Prob(mp.mpf(d),0,1,N); lam=mp.mpf(y)
    y0,_,_,_=pr.parts(lam)
    a=(mp.mpf(d)-1)/3; c=(mp.mpf(d)-4)/3
    def f0(r):
        x=a*r**2/(c+r**2); v,_=S.horner(y0,x); return (a-x)**((lam+1)/2)*v
    out=[]
    for r in ('0.5','1.0'):
        r=mp.mpf(r)
        out.append(mp.nstr((f0(r)/f0(mp.mpf(0))-1)*d,8))
    print('  d=%3d  (f(0.5)/f(0)-1)*d = %s   (f(1)/f(0)-1)*d = %s'%(d,out[0],out[1]))
mp.mp.dps=120
# 2. fit with extra log terms: basis 1, 1/d..1/d^K, log d/d^2, log d/d^3
def fit_basis(ds,ys,funcs):
    A=mp.matrix(len(ds),len(funcs)); b=mp.matrix(len(ds),1)
    for i,(d,y) in enumerate(zip(ds,ys)):
        for k,f in enumerate(funcs): A[i,k]=f(mp.mpf(d))
        b[i]=y
    x,_=mp.qr_solve(A,b); return x
for K in (5,6):
  for logs in (0,1,2):
    funcs=[(lambda d,k=k: d**(-k)) for k in range(K+1)]
    for j in range(logs): funcs.append(lambda d,j=j: mp.log(d)*d**(-(2+j)))
    sel=[(d,y) for d,y in zip(ds,ys) if d>=20]
    x=fit_basis([s[0] for s in sel],[s[1] for s in sel],funcs)
    print('K=%d logs=%d: L=%s  c1=%s  log coeffs: %s'%(K,logs,mp.nstr(x[0],14),mp.nstr(x[1],11),[mp.nstr(x[K+1+j],4) for j in range(logs)]))
# 3. identify c1
c1=mp.mpf('3.677115308')
print('identify c1:',mp.identify(c1,['pi','sqrt(2)','sqrt(3)'],tol=1e-8), mp.identify(c1,tol=1e-8))
