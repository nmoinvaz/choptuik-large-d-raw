import sympy as sp
x,d,l,lam=sp.symbols('x d ell lambda')
c=(d-4)/3; a=1+c
z=c*x/(a-x)            # rho^2
# f(rho) = g(x) y(x); work with derivative operators in rho via x(rho): rho = sqrt(z)
y=sp.Function('y')
g=x**(l/2)*(a-x)**((lam+1)/2)
f=g*y(x)
rho=sp.sqrt(z)
dxdrho=1/sp.diff(rho,x)       # dx/drho
def Drho(F): return sp.diff(F,x)*dxdrho
fp=Drho(f); fpp=Drho(fp)
V=24*(d-1)*(d-4)/(d-4+3*z)**2
expr=(1-z)*fpp+((d-1)/rho-2*(lam+2)*rho)*fp-((lam+1)*(lam+2)+l*(l+d-2)/z-V)*f
expr=sp.simplify(expr/g)
y2,y1,y0=sp.symbols('y2 y1 y0')
e=expr.subs(sp.Derivative(y(x),(x,2)),y2).subs(sp.Derivative(y(x),x),y1).subs(y(x),y0)
e=sp.together(sp.expand(e))
A2=sp.simplify(sp.diff(e,y2)); A1=sp.simplify(sp.diff(e,y1)); A0=sp.simplify(sp.diff(e,y0))
Q=sp.simplify(A1/A2); R=sp.simplify(A0/A2)
print('p1 = y1 coeff:',sp.apart(Q,x))
Rn=sp.factor(R)
print('q = y0 coeff:',Rn)
# compare with paper (4.11) at d=7
Qp=(2*l+7)/(2*x)+(lam-1)/(x-1)+sp.Rational(1,2)/(x-2)
Rp=((lam+l+7)*(lam+l-3)*x-3*l**2-4*(lam+3)*l-(lam+13)*(lam-3))/(4*x*(x-1)*(x-2))
print('d=7 Q diff:',sp.simplify(Q.subs(d,7)-Qp))
print('d=7 R diff:',sp.simplify(R.subs(d,7)-Rp))
