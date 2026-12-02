"""exact_sigma.remainder_sup at omega_inf for J = 200, 800, 1600 (the C3 of D_entire.md 6.3). Run from solver/proof/."""
import sys
sys.path.insert(0, '.')
import exact_sigma as es
from flint import arb, acb, ctx
ctx.prec = 256
w = acb(arb(1) * 2 * arb.pi() / arb("1.64389375"))
for J in (200, 800, 1600):
    print(J, 'remainder_sup =', float(es.remainder_sup(w, J)))
