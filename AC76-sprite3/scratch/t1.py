import sys; sys.path.insert(0,'/home/sprite/wac76/solver/harmony/nlw')
import mpmath as mp, time
import nlw_ss as S
mp.mp.dps=40
# 1. polynomial ODE check on exact modes (independent of sympy): y(x) = f(rho(x))/g(x) should satisfy P y''+Q y'+R y = 0
def ode_residual(d,ell,lam,kappa=1):
    d=mp.mpf(d); a=(d-1)/3; c=(d-4)/3
    fx=S.exact_mode(d,ell,lam)
    P,Q,R=S.polys(d,ell,lam,kappa)
    ev=lambda p,x: sum(ci*x**i for i,ci in enumerate(p))
    def y(x):
        rho=mp.sqrt(c*x/(a-x))
        return fx(rho)/(x**(mp.mpf(ell)/2)*(a-x)**((lam+1)/mp.mpf(2)))
    out=[]
    for x in [mp.mpf('0.3'),mp.mpf('0.7')]:
        y0=y(x); y1=mp.diff(y,x); y2=mp.diff(y,x,2)
        out.append(abs(ev(P,x)*y2+ev(Q,x)*y1+ev(R,x)*y0)/(abs(ev(P,x)*y2)+abs(ev(Q,x)*y1)+abs(ev(R,x)*y0)))
    return max(out)
for d in (5,6,7,9,12):
    for ell,lam in ((0,1),(1,1),(1,0)):
        print(d,ell,lam,mp.nstr(ode_residual(d,ell,lam),3))
print('d=7 U^2 lam=3',mp.nstr(ode_residual(7,0,3),3))
print('mutated kappa=1.01 residual (should be large):',mp.nstr(ode_residual(7,0,3,1.01),3))
