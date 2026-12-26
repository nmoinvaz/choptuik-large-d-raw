import sympy as sp
t,s,e,nu,k0=sp.symbols('t s e nu k0',positive=True)
c=sp.Function('c')(t,s); w=sp.Function('w')(t,s); P=sp.Function('P')(t,s)
n=1/e
r=sp.sqrt(2*n*s)
a2=1+w*e
g=sp.diag(-c**2, a2*n/(2*s)); gi=g.inv(); X=[t,s]
Gam=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(2))/2 for k in range(2)] for j in range(2)] for i in range(2)]
def Ric(i,j):
    return sum(sp.diff(Gam[k][i][j],X[k]) for k in range(2))-sum(sp.diff(Gam[k][i][k],X[j]) for k in range(2))+sum(Gam[k][k][l]*Gam[l][i][j]-Gam[k][j][l]*Gam[l][i][k] for k in range(2) for l in range(2))
def hess(f,i,j): return sp.diff(f,X[i],X[j])-sum(Gam[k][i][j]*sp.diff(f,X[k]) for k in range(2))
phi=nu*P
R=[[sp.simplify(Ric(i,j)-n/r*hess(r,i,j)-k0*sp.diff(phi,X[i])*sp.diff(phi,X[j])) for j in range(2)] for i in range(2)]
grr=sum(gi[i,j]*sp.diff(r,X[i])*sp.diff(r,X[j]) for i in range(2) for j in range(2))
box=sum(gi[i,j]*hess(r,i,j) for i in range(2) for j in range(2))
ang=sp.simplify((n-1)*(1-grr)-r*box)
sq=sp.sqrt(-g.det())
def box2(f): return sum(sp.diff(sq*gi[i,j]*sp.diff(f,X[j]),X[i]) for i in range(2) for j in range(2))/sq
wave=sp.simplify(box2(phi)+n/r*sum(gi[i,j]*sp.diff(r,X[i])*sp.diff(phi,X[j]) for i in range(2) for j in range(2)))
def lead(x,pw=0):
    x=sp.simplify(x*e**pw)
    return sp.series(x,e,0,2).removeO()

for nm,x in (('tt',R[0][0]),('ts',R[0][1]),('ss',R[1][1]),('ang',ang),('wave',wave)):
    x=sp.simplify(x)
    x0=sp.simplify(sp.limit(x,e,0)) if False else sp.simplify(x.subs(e,0))
    print(nm,'e^0:',x0)
    x1=sp.simplify(sp.diff(x,e).subs(e,0))
    print(nm,'e^1:',x1); print()
