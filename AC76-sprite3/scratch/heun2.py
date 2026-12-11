import sympy as sp
x,d,l,lam=sp.symbols('x d ell lambda')
c=(d-4)/3; a=1+c
zz=c*x/(a-x)
# ODE in z=rho^2:  4z(1-z) f_zz + (2d-(4lam+10)z) f_z - [(lam+1)(lam+2)+l(l+d-2)/z - V] f = 0
Vz=24*(d-1)*(d-4)/(d-4+3*zz)**2
g=x**(l/2)*(a-x)**((lam+1)/2)
y2,y1,y0=sp.symbols('y2 y1 y0')
# f(x)=g*y; derivatives wrt x:
gp=sp.simplify(sp.diff(g,x)/g); gpp=sp.simplify(sp.diff(g,x,2)/g)
fx = gp*y0 + y1            # f_x / g
fxx= gpp*y0 + 2*gp*y1 + y2 # f_xx / g
zx=sp.diff(zz,x); zxx=sp.diff(zz,x,2)
fz = fx/zx
fzz= (fxx - zxx*fz)/zx**2
expr=4*zz*(1-zz)*fzz+(2*d-(4*lam+10)*zz)*fz-((lam+1)*(lam+2)+l*(l+d-2)/zz-Vz)*y0
expr=sp.together(sp.simplify(expr))
A2=sp.simplify(sp.diff(expr,y2)); A1=sp.simplify(sp.diff(expr,y1)); A0=sp.simplify(sp.diff(expr,y0))
Q=sp.simplify(A1/A2); R=sp.simplify(A0/A2)
print('Q partial fractions:',sp.apart(Q,x))
print('R factored:',sp.factor(R))
Qp=(2*l+7)/(2*x)+(lam-1)/(x-1)+sp.Rational(1,2)/(x-2)
Rp=((lam+l+7)*(lam+l-3)*x-3*l**2-4*(lam+3)*l-(lam+13)*(lam-3))/(4*x*(x-1)*(x-2))
print('d=7 Q diff:',sp.simplify(Q.subs(d,7)-Qp))
print('d=7 R diff:',sp.simplify(R.subs(d,7)-Rp))
import pickle; pickle.dump((str(Q),str(R)),open('/home/sprite/outac76/scratch/heun_QR.pkl','wb'))
