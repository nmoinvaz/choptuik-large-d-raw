"""glibc pow against the correctly rounded value, at the plan_path arguments' form: (tol/e)^(1/k), k = kt-1 and kt.
x = 10^(k log10 h) for log10 h uniform in [-4, -0.3] (the plan's steps), y = 1.0/k as f64. The exact value is x^y with
the double y exactly, in arb at 400 bits, rounded to the nearest double by picking the nearest of three neighbours."""
import math, sys, numpy as np
from flint import arb, ctx
ctx.prec = 400
kt = int(sys.argv[1]); n = int(sys.argv[2])
rng = np.random.default_rng(5)
bad = {}
for k in (kt - 1, kt):
    y = 1.0 / k
    nb = 0
    ulps = []
    for lh in rng.uniform(-4, -0.3, n):
        x = 10.0 ** (k * lh)
        if not (1e-300 < x < 1e300):
            continue
        g = math.pow(x, y)
        r = arb(x) ** arb(y)
        cands = [math.nextafter(g, 0.0), g, math.nextafter(g, 1.0)]
        errs = [abs(r - arb(c)) for c in cands]
        j = min(range(3), key=lambda i: float(errs[i].mid()))
        if j != 1:
            nb += 1
    bad[k] = nb
    print(f"k {k} (y = 1/{k}): {nb} of {n} samples where glibc pow is not the correctly rounded value", flush=True)
