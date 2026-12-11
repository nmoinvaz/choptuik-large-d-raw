import sympy as sp
z, y, w, eps, al = sp.symbols('z y w epsilon alpha', positive=True)
s = z - 1
# scaling check: S(x) = eps sigma(eps x^2), D = 1/eps
x = sp.symbols('x', positive=True)
sig = sp.Function('sigma')
S = eps*sig(eps*x**2)
D = 1/eps
orig = sp.diff(S, x, 2) - (al*S - D*S**2 + x*sp.diff(S, x)*(1 - S) - (D + 1)*sp.diff(S, x)/x)
W = eps*x**2
sw = sp.diff(sig(w), w); sww = sp.diff(sig(w), w, 2)
scaled = eps*(eps*(4*w*sww + 2*sw) - (al*sig(w) - sig(w)**2 + 2*(w - 1 - eps - eps*w*sig(w))*sw))
# express orig in w
orig_w = orig.doit()
orig_w = orig_w.subs(x, sp.sqrt(w/eps))
orig_w = sp.simplify(orig_w.doit())
d = sp.simplify(orig_w - scaled)
print('scaling residual:', d)
