import sympy as sp
n,x,p,m,a,c,pt,mt,at,px,mx,ax,cx,atx,axx = sp.symbols('n x p m a c pt mt at px mx ax cx atx axx')
R = (p**2+m**2+(n-1)*(1-a**2))/2
flux = c*(p**2-m**2)/(2*x)
# hypotheses as lhs - rhs = 0
hc = x*cx - (n-1)*c*(a**2-1)
hp = x*(x-c)*px - (-x*pt + x*cx*p - c*p + n*c*(p+m)/2)
hm = x*(x+c)*mx - (-x*mt - x*cx*m + c*m - n*c*(p+m)/2)
# ---- identity 1, form A
ha = x*ax - a*R
Rt = p*pt + m*mt - (n-1)*a*at
Rx = p*px + m*mx - (n-1)*a*ax
hat = x*atx - (at*R + a*Rt)          # d_tau of ha (x a_x = a R), a_{x tau} = a_{tau x} = atx
haxx = ax + x*axx - (ax*R + a*Rx)    # d_x of ha
E = (at + x*ax)/a - flux
fluxx = cx*(p**2-m**2)/(2*x) + c*(p*px - m*mx)/x - c*(p**2-m**2)/(2*x**2)
Ex = (atx + ax + x*axx)/a - (at + x*ax)*ax/a**2 - fluxx
# sanity: Ex is d/dx of E treating jets as functions
X = sp.Symbol('X')
f = {s: sp.Function(str(s)+'_f')(X) for s in (p,m,a,c,at,ax)}
Ef = E.subs({x:X, **f})
dEf = sp.diff(Ef, X)
d = {sp.Derivative(f[p],X):px, sp.Derivative(f[m],X):mx, sp.Derivative(f[a],X):ax, sp.Derivative(f[c],X):cx,
     sp.Derivative(f[at],X):atx, sp.Derivative(f[ax],X):axx}
dEf = dEf.subs(d).subs({v:k for k,v in f.items()}).subs(X,x)
print("Ex chain rule ok:", sp.simplify(dEf - Ex) == 0)
goal = x*Ex + (n-1)*a**2*E
# eliminate successively
def elim(T, h, v):
    co = sp.cancel(sp.diff(h, v))
    al = sp.cancel(sp.diff(T, v))  # T linear in v?
    assert sp.diff(T, v, 2) == 0 or True
    k = sp.cancel(al/co)
    return sp.cancel(T - k*h), k
T = sp.cancel(goal)
coefs = {}
for h, v, name in ((haxx, axx, 'haxx'), (hat, atx, 'hat'), (hp, px, 'hp'), (hm, mx, 'hm')):
    assert sp.diff(sp.expand(sp.numer(sp.together(T))), v, 2) == 0
    T, k = elim(T, h, v); coefs[name] = sp.factor(k)
# ax: nonlinear; T(ax) - T(aR/x) divisible by ha
Tsub = sp.cancel(T.subs(ax, a*R/x))
k = sp.cancel((T - Tsub)/ha); coefs['ha'] = sp.factor(k); T = sp.cancel(Tsub)
Tsub = sp.cancel(T.subs(cx, (n-1)*c*(a**2-1)/x))
k = sp.cancel((T - Tsub)/hc); coefs['hc'] = sp.factor(k); T = sp.cancel(Tsub)
print("form A remainder:", T)
for kk, vv in coefs.items(): print(" ", kk, ":", vv)
# verify
tot = goal - sum(coefs[k]*h for k,h in (('haxx',haxx),('hat',hat),('hp',hp),('hm',hm),('ha',ha),('hc',hc)))
print("A verify:", sp.cancel(tot))
# ---- identity 2, form S
hs = at - a*(flux - R)                         # slaving a_tau/a = flux - R (times a)
fluxx2 = fluxx
hsx = atx - (ax*(flux - R) + a*(fluxx2 - Rx))   # d_x of slaving; atx = a_{tau x} = a_{x tau}
H = x*ax/a - R
Ht = x*atx/a - x*ax*at/a**2 - Rt               # d_tau of H, with a_{x tau} = atx
goal2 = Ht - (n-1)*a**2*H
T = sp.cancel(goal2); co2 = {}
for h, v, name in ((hsx, atx, 'hsx'), (hp, px, 'hp'), (hm, mx, 'hm')):
    T, k = elim(T, h, v); co2[name] = sp.factor(k)
Tsub = sp.cancel(T.subs(at, a*(flux-R))); k = sp.cancel((T-Tsub)/hs); co2['hs'] = sp.factor(k); T = Tsub
Tsub = sp.cancel(T.subs(cx, (n-1)*c*(a**2-1)/x)); k = sp.cancel((T-Tsub)/hc); co2['hc'] = sp.factor(k); T = Tsub
print("form S remainder:", sp.cancel(T))
for kk, vv in co2.items(): print(" ", kk, ":", vv)
# mutation controls quick: flux flipped in slaving
hsm = at - a*(-flux - R)
