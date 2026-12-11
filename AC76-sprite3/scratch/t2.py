import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp
import nlw_ss as S
mp.mp.dps=40
d=mp.mpf(7); ell=0; lam=3
a=(d-1)/3; c=(d-4)/3
fx=S.exact_mode(d,ell,lam)
print('fx(0.5)=',fx(mp.mpf('0.5')), 'U^2=',S.U_of(d,mp.mpf('0.5'))**2)
P,Q,R=S.polys(d,ell,lam,1)
ev=lambda p,x: sum(ci*x**i for i,ci in enumerate(p))
def y(x):
    rho=mp.sqrt(c*x/(a-x))
    return fx(rho)/(x**(mp.mpf(ell)/2)*(a-x)**((lam+1)/mp.mpf(2)))
x=mp.mpf('0.3')
y0=y(x); y1=mp.diff(y,x); y2=mp.diff(y,x,2)
print(y0,y1,y2)
print(ev(P,x)*y2, ev(Q,x)*y1, ev(R,x)*y0)
