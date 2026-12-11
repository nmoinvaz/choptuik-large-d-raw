import sys
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
np.set_printoptions(linewidth=200, precision=4)
m, sol = fd.build_model('/home/sprite/outac78/ec/ec_k13_za05_d20.json','R1')
l0,cs,h0,rad0 = m.pieces[0]
print('rad0',rad0,'h0',h0, 'n pieces', len(m.pieces), 'c', m.c)
K=48
circ=np.exp(2j*np.pi*np.arange(K)/K)
for frac in [0.05,0.1,0.15,0.25]:
    rho=frac*rad0
    f=m.fields_piece(0,rho*circ)
    P,Rm,S,D=m.sonic_mats(f)
    tD=m.taylor(D,rho,12); tP=m.taylor(P,rho,12)
    print('frac',frac,'D coeffs real', tD.real[:6], 'imag max', np.abs(tD.imag).max(), 'P imag', np.abs(tP.imag).max(), 'P0', tP[0].real.ravel())
# check the field values on the circle: are w,V,z,q conj-symmetric?
rho=0.25*rad0
l=rho*circ
w=fd.polyval_c(cs[0],l)
print('w conj-sym err', np.abs(w[1:]-np.conj(w[:0:-1])).max())
x,R,V,a,A,Rx,Vx=m.fields_piece(0,l)
for nm,v in [('x',x),('R',R),('V',V),('a',a),('A',A),('Rx',Rx),('Vx',Vx)]:
    print(nm,'conj-sym err', np.abs(v[1:]-np.conj(v[:0:-1])).max())
