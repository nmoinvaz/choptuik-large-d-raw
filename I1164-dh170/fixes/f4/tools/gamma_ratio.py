"""PYTHONPATH=<checkout>/solver/proof python3 gamma_ratio.py: radius of la.gamma (detla) over the radius of arb's gamma at balls of
centre x0 and radius rho, 256 bits. The detla radius is the first-order Cauchy bound 2 rho M / R, R = 1/4, so it is linear
in rho and the ratio to the old radius (|Gamma'| rho) depends on x0, not on rho, until rho nears R."""
import la
from flint import arb, acb, ctx
ctx.prec = 256
for x0 in ("0.75", "1.3", "2.5"):
    for rho in ("1e-77", "1e-12", "1e-9", "1e-6", "1e-3", "1e-2"):
        x = acb(arb(x0).mid() + arb(0, arb(rho)))
        old, new = x.gamma(), la.gamma(x)
        print(x0, rho, f"old rad {float(old.real.rad()):.2e} new rad {float(new.real.rad()):.2e} "
              f"ratio {float(new.real.rad()) / float(old.real.rad()):.1f}", "overlap", old.overlaps(new))
