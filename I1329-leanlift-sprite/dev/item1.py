from sympy import *
x,w,psi,a,n=symbols("x w psi a n",positive=True)
g=2*w*(1-psi)-psi**2
q=2*a**2*g/(w*(w+2))
b=1+q/(n-1); c=x*(1+w); p=a*psi/w; m=-a*(2-psi)/(w+2)
wp=(1+w)*(q-1)/x
psip=n*(1+w)*(w-(1+w)*psi)/(x*w*(w+2))
D=lambda f: simplify(diff(f,x)+diff(f,w)*wp+diff(f,psi)*psip)
bp,cp,pp,mp=[D(f) for f in (b,c,p,m)]
z=lambda e: simplify(together(e))
print(z(x*cp-(n-1)*c*(b-1)))
print(z(x*bp-b*(p**2+m**2)+(n-1)*b*(b-1)))
print(z(x*(x-c)*pp-((n-1)*c*(b-1)*p-c*p+n/2*c*(p+m))))
print(z(x*(x+c)*mp-(-(n-1)*c*(b-1)*m+c*m-n/2*c*(p+m))))
print(z((n-1)*(b-1)-p**2-m**2+c/x*(p**2-m**2)))
print("cp",z(cp-(1+w)*q))
