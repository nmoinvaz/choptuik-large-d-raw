import sys
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
import fluid_css_modes as fm
np.set_printoptions(linewidth=200, precision=6)
m, sol = fd.build_model('/home/sprite/outac78/ec/ec_k13_za05_d20.json','R1')
bg=m.bg
xm=m.xa
print('xa',xm,'dl',m.dl,'radx',m.radx)
# gauge mode at x_m from the background: y=(2R+xRx, xVx, x a_x, x A_x) with a_x etc from ODE: use Lq,Lz? use finite difference of Background.eval
def fields_real(x):
    ev=bg.eval(x); return fm.to_fields(x, ev)
def gauge(x,h=1e-6):
    f=lambda xx: np.array([fields_real(xx)[i] for i in (0,1,2,3)])   # R,V,a,A
    d=(f(x*(1+h))-f(x*(1-h)))/(2*h)       # x d/dx
    R,V,a,A=f(x)
    return np.array([2*R+d[0], d[1], d[2], d[3]])
for x in [0.02, 0.05, 0.1, 0.2]:
    g=gauge(x)
    kap=np.array([1.0+0j])
    # centre series at x
    yc,_=m.centre_solution(kap,x)
    print('x',x,'gauge',g/g[0]*1.0,' y_c(1)/y_c[0]',(yc[0]/yc[0,0]).real)
# ODE residual of the centre series
kap=1.7
def Amat_real(x,kap):
    f=fields_real(x)
    R,V,a,A,Rx,Vx=f
    C,B,Ga,GA=fd.lin_flat()(np.array([x]),np.array([R]),np.array([V]),np.array([a]),np.array([A]),np.array([Rx]),np.array([Vx]),bg.k)
    C=C[0].real;B=B[0].real
    Ci=np.linalg.inv(C)
    M=np.zeros((4,4)); M[:2,:]=-Ci@B; M[:2,:2]+=kap*Ci; M[2]=Ga[0].real; M[3]=GA[0].real
    return M
for x in [0.02,0.05]:
    h=1e-5
    y1=m.centre_solution(np.array([kap+0j]),x*(1+h))[0][0]
    y0=m.centre_solution(np.array([kap+0j]),x*(1-h))[0][0]
    yp=(y1-y0)/(2*x*h)
    y=m.centre_solution(np.array([kap+0j]),x)[0][0]
    print('x',x,'|y| ',np.abs(y).max(),' ODE residual', np.abs(yp-Amat_real(x,kap)@y).max()/np.abs(yp).max())
