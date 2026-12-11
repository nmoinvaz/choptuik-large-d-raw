import sympy as sp
r,d,l,lam,x=sp.symbols('rho d ell lambda x',positive=True)
U=2*sp.sqrt(2*(d-1)*(d-4))/(d-4+3*r**2)
prof=(1-r**2)*sp.diff(U,r,2)+((d-1)/r-4*r)*sp.diff(U,r)-2*U+U**3
print('profile ODE residual (should be 0):',sp.simplify(prof))
# also check by deriving (D+2)(D+1)U - Lap U - U^3 for radial
# linearization operator
V=3*U**2
f=sp.Function('f')
def T(fx):
    return (1-r**2)*sp.diff(fx,r,2)+((d-1)/r-2*(lam+2)*r)*sp.diff(fx,r)-((lam+1)*(lam+2)+l*(l+d-2)/r**2-V)*fx
# exact modes: time translation (l=0, lam=1): (rho U)'
f1=sp.diff(r*U,r)
print('time translation l=0 lam=1:',sp.simplify(T(f1).subs({l:0,lam:1})))
f2=sp.diff(U,r)
print('space translation l=1 lam=1:',sp.simplify(T(f2).subs({l:1,lam:1})))
f3=(1-r**2)*sp.diff(U,r)-r*U
print('boost l=1 lam=0:',sp.simplify(T(f3).subs({l:1,lam:0})))
# d=7 U^2 mode lam=3
f4=U**2
print('d=7 U^2 lam=3:',sp.simplify(T(f4).subs({d:7,l:0,lam:3})))
print('d=9 U^2 lam=? check generic lam solve:')
