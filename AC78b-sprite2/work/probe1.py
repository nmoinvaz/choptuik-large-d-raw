import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/wac78b/solver/matter')
import fluid_css_modes as fm
t0=time.time()
bg, sol, r = fm.build('/home/sprite/outac78/ec/ec_k13_za05_d20.json')
print('build', time.time()-t0, 'xs', bg.xs, 'k', bg.k)
t0=time.time()
lin = fm.linear_system()
print('lin', time.time()-t0)
np.set_printoptions(linewidth=200, precision=5)
for x in [1e-3*bg.xs, 1e-2*bg.xs, 0.5*bg.xs, 0.99*bg.xs, 0.9999*bg.xs]:
    ev = bg.eval(x); R,V,a,A,Rx,Vx = fm.to_fields(x, ev)
    co = lin(x,R,V,a,A,Rx,Vx,bg.k)
    print('x/xs', x/bg.xs, 'R,V,a,A', R,V,a,A)
    print(' Cm', co['Cm'].ravel(), 'det', np.linalg.det(co['Cm']))
    print(' Bm', co['Bm'].ravel())
    print(' Ga', co['Ga'], 'GA', co['GA'], 'Hm', co['Hm'])
