"""Checks the D-dependence of the regular Taylor coefficients of the D-dimensional Emden equation
psi'' + (D-1)/xi psi' = exp(-psi), psi(0)=psi'(0)=0 (Sire-Chavanis cond-mat/0204303 Eq. (13),(16)),
and shows which D make a coefficient's denominator vanish. --mutate flips exp(-psi) -> exp(+psi) (control: must change the coefficients)."""
import sys, sympy as sp
D, x = sp.symbols("D xi"); mut = "--mutate" in sys.argv
N = 4; a = sp.symbols("a1:%d" % (N + 1)); psi = sum(a[k] * x ** (2 * k + 2) for k in range(N))
rhs = sp.exp(psi if mut else -psi)
eq = sp.series(sp.diff(psi, x, 2) + (D - 1) / x * sp.diff(psi, x) - rhs, x, 0, 2 * N).removeO()
sol = {}
for k in range(N):
    c = sp.expand(eq).coeff(x, 2 * k)
    s = sp.solve(c.subs(sol), a[k])[0]; sol[a[k]] = sp.factor(s)
for k in range(N): print(f"xi^{2*k+2}:", sol[a[k]])
print("poles in D of the coefficients:", sorted({r for k in range(N) for r in sp.roots(sp.denom(sp.together(sol[a[k]])), D)}))
