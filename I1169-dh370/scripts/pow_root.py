"""glibc pow(x, 1.0/k) against the correctly rounded exact root x^(1/k), at plan_path's arguments (x = tol/e, h = x^(1/k)).
log10 h uniform in [-4, -0.3] as in I1169-dh170/libm/pow_cr.py; arb at 400 bits; k = kt-1 and kt."""
import math, sys, numpy as np
from flint import arb, ctx
ctx.prec = 400
kt, n = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(5)
for k in (kt - 1, kt):
    y = 1.0 / k
    d = (arb(y) * k - 1)               # k*fl(1/k) - 1: the exponent's relative error
    nb, ul = 0, []
    for lh in rng.uniform(-4, -0.3, n):
        x = 10.0 ** (k * lh)
        g = math.pow(x, y)
        r = arb(x) ** (arb(1) / k)
        c = [math.nextafter(g, 0.0), g, math.nextafter(g, 1.0)]
        e = [abs(r - arb(v)) for v in c]
        j = min(range(3), key=lambda i: float(e[i].mid()))
        # the correctly rounded root, in ulps of g away from glibc's value
        if j != 1:
            nb += 1
        ul.append(float(((arb(g) - r) / (arb(math.ulp(g)))).mid()))
    ul = np.abs(ul)
    print(f"k {k}: k*fl(1/k)-1 = {float(d.mid()):+.3e}; glibc pow(x, fl(1/k)) differs from the correctly rounded x^(1/k) in {nb} of {n}; "
          f"|pow - exact| in ulps: median {np.median(ul):.2f}, 90% {np.quantile(ul, .9):.2f}, max {ul.max():.2f}", flush=True)
