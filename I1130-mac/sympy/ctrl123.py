from fractions import Fraction as F
def R(n,p,m,a): return (p**2+m**2+(n-1)*(1-a**2))/2
def Rt(n,p,m,a,pt,mt,at): return p*pt+m*mt-(n-1)*a*at
def Rx(n,p,m,a,px,mx,ax): return p*px+m*mx-(n-1)*a*ax
def flux(x,p,m,c): return c*(p**2-m**2)/(2*x)
def fluxx(x,p,m,c,px,mx,cx): return cx*(p**2-m**2)/(2*x)+c*(p*px-m*mx)/x-c*(p**2-m**2)/(2*x**2)
def solve_cpm(n,x,p,m,a,c,pt,mt):
    cx=(n-1)*c*(a**2-1)/x
    px=(-x*pt+x*cx*p-c*p+n*c*(p+m)/2)/(x*(x-c))
    mx=(-x*mt-x*cx*m+c*m-n*c*(p+m)/2)/(x*(x+c))
    return cx,px,mx
# form A control: n-1 -> n
n,x,p,m,a,c,pt,mt,at=F(3),F(1,2),F(1),F(0),F(2),F(1,4),F(0),F(0),F(1)
cx,px,mx=solve_cpm(n,x,p,m,a,c,pt,mt)
ax=a*R(n,p,m,a)/x
atx=(at*R(n,p,m,a)+a*Rt(n,p,m,a,pt,mt,at))/x
axx=(ax*R(n,p,m,a)+a*Rx(n,p,m,a,px,mx,ax)-ax)/x
E=(at+x*ax)/a-flux(x,p,m,c)
Ex=(atx+ax+x*axx)/a-(at+x*ax)*ax/a**2-fluxx(x,p,m,c,px,mx,cx)
print("A:",dict(n=n,x=x,p=p,m=m,a=a,c=c,pt=pt,mt=mt,at=at,px=px,mx=mx,ax=ax,cx=cx,atx=atx,axx=axx))
print("  x Ex =",x*Ex," -(n-1)a^2E =",-(n-1)*a**2*E," -n a^2 E =",-n*a**2*E)
# form S control: flux flipped in the slaving (mc_check --mutate=flux)
n,x,p,m,a,c,pt,mt,ax=F(3),F(1,2),F(1),F(0),F(2),F(1,4),F(0),F(0),F(1)
cx,px,mx=solve_cpm(n,x,p,m,a,c,pt,mt)
at=a*(-flux(x,p,m,c)-R(n,p,m,a))
atx=ax*(-flux(x,p,m,c)-R(n,p,m,a))+a*(-fluxx(x,p,m,c,px,mx,cx)-Rx(n,p,m,a,px,mx,ax))
H=x*ax/a-R(n,p,m,a)
Ht=x*atx/a-x*ax*at/a**2-Rt(n,p,m,a,pt,mt,at)
print("S mut:",dict(n=n,x=x,p=p,m=m,a=a,c=c,pt=pt,mt=mt,at=at,px=px,mx=mx,ax=ax,cx=cx,atx=atx))
print("  Ht =",Ht," (n-1)a^2H =",(n-1)*a**2*H)
# unmutated sanity at same free jets
at=a*(flux(x,p,m,c)-R(n,p,m,a))
atx=ax*(flux(x,p,m,c)-R(n,p,m,a))+a*(fluxx(x,p,m,c,px,mx,cx)-Rx(n,p,m,a,px,mx,ax))
Ht=x*atx/a-x*ax*at/a**2-Rt(n,p,m,a,pt,mt,at)
print("  unmutated Ht =",Ht," (n-1)a^2H =",(n-1)*a**2*H)
# slaving control: q swapped
n,x,p,m,a,c=F(3),F(1,2),F(1),F(0),F(2),F(1,4)
at=a*(flux(x,p,m,c)-R(n,p,m,a)); B=1/a**2; Bt=-2*at/a**3
q=((x-c)*p**2+(x+c)*m**2)/x; qs=((x+c)*p**2+(x-c)*m**2)/x
print("slav: at=",at,"B=",B,"Bt=",Bt,"rhs=",((n-1)+q)*B-(n-1),"rhs_sw=",((n-1)+qs)*B-(n-1))
