import sympy as sp, sys
x, n = sp.symbols("x n", positive=True); e = 1/n
Pi, Ps, hE, g = (sp.Function(s)(x) for s in ("Pi","Ps","hE","g"))
c, Pb, Sb = (sp.Function(s)(x) for s in ("c","Pb","Sb"))
def red(expr):
    # c' = e x c E, E eliminated: keep c as a function; g' = e x hE
    for _ in range(8):
        for j in range(6,0,-1):
            expr = expr.subs(g.diff(x,j), sp.diff(e*x*hE, x, j-1))
    return sp.expand(expr)
dd = lambda f: f.diff(x)
ds = lambda f: -f.diff(x) - n*f/x
def P(k, f, start):
    ops = [dd, ds] if start=="S" else [ds, dd]
    for i in range(k): f = ops[i%2](f)
    return f
hc = c*g
# perturbation equations
Pit = -x*Pi.diff(x) - Pi + x**(-n)*(x**n*(c*Ps + hc*Sb)).diff(x)
Pst = -x*Ps.diff(x) - Ps + (c*Pi + hc*Pb).diff(x)
def level_rhs(k):
    # d/dtau of P_k Pi (type S start) and P_k Ps (type V start)
    def Pt(f, start, Ft):    # apply P_k to a function replaced by its tau-derivative
        return P(k, Ft, start)
    return P(k, Pit, "S"), P(k, Pst, "V")
def basis_expand(expr, f, start, k, extra=0):
    # expr linear in f and its x-derivatives: expr = sum_i a_i P_i f, i <= k+extra
    K = k+extra
    F = sp.symbols(f"F0:{K+2}")
    def lin(ex):
        ex = sp.expand(ex)
        for i in range(K+1, 0, -1): ex = ex.subs(f.diff(x,i), F[i])
        return sp.expand(ex.subs(f, F[0]))
    rest = lin(expr); a = {}
    for i in range(K+1, -1, -1):
        pi = lin(P(i, f, start)); top = pi.coeff(F[i])
        if top == 0: continue
        co = sp.simplify(rest.coeff(F[i])/top)
        a[i] = co; rest = sp.expand(rest - co*pi)
    assert sp.simplify(rest) == 0, rest
    return a
if __name__ == "__main__":
    k = int(sys.argv[1])
    rP, rS = level_rhs(k)
    for name, r, start in (("Pi eq", rP, "S"), ("Ps eq", rS, "V")):
        r = red(r)
        # split into parts linear in (Pi,Ps), hE, g
        for fld, st in ((Pi,"S"),(Ps,"V"),(hE,"S"),(g,"S")):
            sub = {f: 0 for f in (Pi,Ps,hE,g) if f != fld}
            part = r
            for f0 in (Pi,Ps,hE,g):
                if f0 != fld: part = part.subs(f0, 0).doit()
            part = sp.expand(part)
            if part == 0: continue
            a = basis_expand(part, fld, st, k, extra=1)
            print(name, "part in", fld.func.__name__, ":")
            for i, co in sorted(a.items(), reverse=True): print("   P_%d: %s" % (i, co))
