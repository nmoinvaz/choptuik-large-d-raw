"""Does acb_series multiplication keep the midpoint of the product of the midpoints when the coefficients carry relative radius r?"""
import random, flint
from flint import acb, arb, acb_series, ctx
ctx.prec = 256
random.seed(1)
L = 23
def mk(rr, scale):
    mids = [acb(arb(random.uniform(-1, 1) * scale ** k)) for k in range(L)]
    ball = [acb(arb(z.real.mid(), abs(z.real.mid()) * rr), arb(0, 0)) for z in mids]
    return mids, ball
print("python-flint", flint.__version__)
for scale in (1.0, 0.3, 0.05):
  for rr in (0.0, 1e-16, 1e-12, 1e-8, 1e-3):
    ctx.cap = L
    am, ab = mk(rr, scale); bm, bb = mk(rr, scale)
    pm = acb_series(am, prec=L) * acb_series(bm, prec=L)
    pb = acb_series(ab, prec=L) * acb_series(bb, prec=L)
    cm, cb = pm.coeffs(), pb.coeffs()
    worst = max(float(abs(cb[k].real.mid() - cm[k].real.mid()) / (abs(cm[k].real.mid()) + 1e-300)) for k in range(L))
    wabs = max(float(abs(cb[k].real.mid() - cm[k].real.mid())) for k in range(L)) / max(float(abs(c.real.mid())) for c in cm)
    print(f"decay {scale:4}  rel radius {rr:7.0e}  worst per-coefficient mid shift {worst:.2e}   relative to max coefficient {wabs:.2e}")
print("--- same data, three ways, rel radius 1e-3, decay 1.0")
from flint import acb_poly
random.seed(7); ctx.cap = L
am, ab = mk(1e-3, 1.0); bm, bb = mk(1e-3, 1.0)
loop = [sum((ab[i] * bb[k - i] for i in range(k + 1)), acb(0)) for k in range(L)]
ser = (acb_series(ab, prec=L) * acb_series(bb, prec=L)).coeffs()
pol = (acb_poly(ab) * acb_poly(bb)).coeffs()[:L]
pm = (acb_series(am, prec=L) * acb_series(bm, prec=L)).coeffs()
mxc = max(float(abs(c.real.mid())) for c in pm)
for nm, r in (("python loop of ball products", loop), ("acb_series *", ser), ("acb_poly *", pol)):
    print(f"{nm:30s} mid shift vs product of mids, relative to max coefficient: {max(float(abs(r[k].real.mid() - pm[k].real.mid())) for k in range(L)) / mxc:.2e}")
