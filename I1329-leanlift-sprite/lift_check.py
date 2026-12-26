from sympy import *
w,a,n,x=symbols("w a n x",positive=True); F=Function("F")(w)      # F = psi
N=n/(2*(1-2*a**2)); kap=2*a**2/(1-2*a**2)
dF=2*N*((1+w)*F-w)/(w*(w+2)+kap*(w+F)**2)
p=a*F/w; m=-a*(2-F)/(w+2); q=2*a**2*(2*w*(1-F)-F**2)/(w*(w+2)); b=1+q/(n-1); c=x*(1+w)
wx=(1+w)*(q-1)/x                                                  # dw/dx along the curve
D=lambda f:(diff(f,w).subs(Derivative(F,w),dF))*wx+diff(f,x)
z=lambda e:simplify(together(e))
bad=lambda e:print(z(e))
bad(x*D(c)-(n-1)*c*(b-1)); bad(x*D(b)-b*(p**2+m**2)+(n-1)*b*(b-1))
bad(x*(x-c)*D(p)-((n-1)*c*(b-1)*p-c*p+n/2*c*(p+m))); bad(x*(x+c)*D(m)-(-(n-1)*c*(b-1)*m+c*m-n/2*c*(p+m)))
bad((n-1)*(b-1)-p**2-m**2+c/x*(p**2-m**2)); bad(((c-x)*p-(c+x)*m)/(2*x)-a)
print("1-q", z(1-q-(1-2*a**2)*(w*(w+2)+kap*(w+F)**2)/(w*(w+2))))
print("control", z(x*(x-c)*D(p)-((n-1)*c*(b-1)*p-c*p+n/3*c*(p+m)))!=0)
N0=symbols("N0"); print("p,m,q at the cone:", limit(p.subs(F,N0/(N0-1)*w),w,0), limit(m.subs(F,N0/(N0-1)*w),w,0), simplify(limit(q.subs(F,N0/(N0-1)*w),w,0)))
