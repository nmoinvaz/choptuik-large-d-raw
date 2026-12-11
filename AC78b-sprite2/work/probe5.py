import sys
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
import fluid_css_modes as fm
np.set_printoptions(linewidth=200, precision=6)
m, sol = fd.build_model('/home/sprite/outac78/ec/ec_k13_za05_d20.json','R1')
bg=m.bg
def Amat_real(x,kap):
    ev=bg.eval(x); R,V,a,A,Rx,Vx=fm.to_fields(x,ev)
    C,B,Ga,GA=fd.lin_flat()(np.array([x]),np.array([R]),np.array([V]),np.array([a]),np.array([A]),np.array([Rx]),np.array([Vx]),bg.k)
    C=C[0].real;B=B[0].real
    Ci=np.linalg.inv(C)
    M=np.zeros((4,4)); M[:2,:]=-Ci@B; M[:2,:2]+=kap*Ci; M[2]=Ga[0].real; M[3]=GA[0].real
    return M
kap=1.7
P0,R0=m.sP[0],m.sR[0]
i=m.sonic_row()
r=np.zeros(4); r[:2]=kap*P0[i]-R0[i,:2]; r[2:]=-R0[i,2:]
# null space
U,sv,Vh=np.linalg.svd(r.reshape(1,4)); N=Vh[1:].T     # (4,3)
print('r',r,'null dim',N.shape)
y0=N@np.array([0.3,-0.5,0.8])
Y=m.sonic_map(np.array([kap+0j]),-0.03)[0]       # (4,4) columns for e_j
for lval in [-0.03,-0.05,-0.08]:
    h=1e-5
    Yp=m.sonic_map(np.array([kap+0j]),lval+h)[0]@y0
    Ym=m.sonic_map(np.array([kap+0j]),lval-h)[0]@y0
    y=m.sonic_map(np.array([kap+0j]),lval)[0]@y0
    yd=(Yp-Ym)/(2*h)
    x=m.c*np.exp(lval)
    res=yd-x*Amat_real(x,kap)@y
    print('l',lval,'ODE residual (l-form)',np.abs(res).max(),' |ydot|',np.abs(yd).max())
# propagate test: compare Taylor-step propagation with scipy RK from l1
from scipy.integrate import solve_ivp
l1=m.pieces[1][0]
ys=m.sonic_map(np.array([kap+0j]),l1)[0]@y0
lm=m.dl
Yprop=m.propagate(np.array([kap+0j]), (m.sonic_map(np.array([kap+0j]),l1)[0]@N)[None].astype(complex) if False else m.sonic_map(np.array([kap+0j]),l1), 1, lm)[0]@y0
f=lambda l,y: (m.c*np.exp(l))*Amat_real(m.c*np.exp(l),kap)@y
sol_=solve_ivp(f,[l1,lm],ys.real,rtol=1e-12,atol=1e-14,method='DOP853')
print('propagate vs RK:',Yprop.real, sol_.y[:,-1], 'rel diff', np.abs(Yprop.real-sol_.y[:,-1]).max()/np.abs(Yprop).max(), 'imag', np.abs(Yprop.imag).max())
print('diag', m.diag['sonic_tail'])
print('---- piece series check')
for i in [1,2,5,10,20]:
    l0,cs,h,rad=m.pieces[i]
    A0,A1=m.pAb[i]
    for d in [0.0,-0.5*h,-h]:
        x=m.c*np.exp(l0+d)
        ser=sum((A0[j]+kap*A1[j])*d**j for j in range(A0.shape[0]))
        ref=x*Amat_real(x,kap)
        print(' piece',i,'l0',round(l0,4),'h',round(h,4),'d/h',d/h,'series vs direct',np.abs(ser-ref).max()/np.abs(ref).max(), 'tail', np.abs(A0[-1]).max()*h**(A0.shape[0]-1)/np.abs(ref).max())
