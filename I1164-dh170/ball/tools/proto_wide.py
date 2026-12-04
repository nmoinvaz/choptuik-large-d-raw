import sys, runpy, os
sys.path.insert(0, os.getcwd())
from flint import arb, ctx
import detla
_orig = detla.sincos
def sincos_wide(x):
    with detla._Prec():
        m, rho = detla._mid_rho(x)
        if rho == 0 or not rho < arb("1.5"):
            return _orig(x)
        lo = (m - rho).lower(); hi = (m + rho).upper()
        sl, cl, sh, ch = lo.sin(), lo.cos(), hi.sin(), hi.cos()
        def mono(a, b):
            return (a > 0 and b > 0) or (a < 0 and b < 0)
        s0, c0 = _orig(x)
        s = sl.union(sh) if mono(cl, ch) else s0
        c = cl.union(ch) if mono(sl, sh) else c0
        return s, c
detla.sincos = sincos_wide
sys.argv = ["b5_bounds.py", "--kappa=0.3", "--Z=0.0085", "--json=/tmp/x_wide.json"]
runpy.run_path("b5_bounds.py", run_name="__main__")
