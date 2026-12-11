# background built with nsonic = 28 and 36 (rest equal): R0, x_a, dl and the fields at a few x
import sys, os
sys.path.insert(0, os.path.expanduser('CHECKOUT/solver/matter'))
from flint import ctx
import fluid_css_modes as fm
ctx.prec = 512
sol = sys.argv[1]
out = {}
for ns in (int(sys.argv[2]),):
    bg, s, rr = fm.build(sol, tol=26.0, nsonic=ns, nstep=28, ncentre=30)
    out[ns] = bg
    print('nsonic %d: R0 %s  xa %s  dl %s  xs %.15f  pieces %d' % (ns, bg.R0.str(20, radius=False), bg.xa.str(15, radius=False), bg.dl.str(15, radius=False), bg.xs, len(bg.pieces)))
for x in (0.003, 0.05, 0.3, 0.6, 0.9, 0.99):
    xx = x * out[int(sys.argv[2])].xs
    e1 = out[int(sys.argv[2])].eval(xx)
    print('x = %.3f xs: w %.16e V %.16e z %.16e q %.16e' % (x, e1[0], e1[1], e1[2], e1[3]))
