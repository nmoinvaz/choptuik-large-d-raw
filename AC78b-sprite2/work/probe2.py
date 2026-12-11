import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/wac78b/solver/matter')
import fluid_css_modes as fm
np.set_printoptions(linewidth=200, precision=6, suppress=True)
bg, sol, r = fm.build('/home/sprite/outac78/ec/ec_k13_za05_d20.json')
lin = fm.linear_system()
def Amat(x, kap):
    ev = bg.eval(x); R,V,a,A,Rx,Vx = fm.to_fields(x, ev)
    co = lin(x,R,V,a,A,Rx,Vx,bg.k)
    C,B = co['Cm'], co['Bm']
    Ci = np.linalg.inv(C)
    M = np.zeros((4,4), dtype=complex)
    M[:2,:] = Ci @ (-B)
    M[:2,:2] += kap*Ci
    M[2,:] = co['Ga']; M[3,:] = co['GA']
    return M, co
for kap in [0.0, 1.0, 2.8105525488]:
    for x in [1e-4*bg.xs, 1e-3*bg.xs]:
        M, co = Amat(x, kap)
        M1 = x*M
        print('kappa', kap, 'x', x, 'eig(x A)', np.sort_complex(np.linalg.eigvals(M1)))
# order-x^0 coefficient of A: x A  vs kappa
x=1e-3*bg.xs
M0,_=Amat(x,0.0); Mk,_=Amat(x,1.0)
print('dA/dkappa at small x', (Mk-M0).real)
print('x*A kappa=0', (x*M0).real)
