import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import numpy as np
import euler_radial_checks as C, euler_radial_E as E
from flint import arb, acb
class A: n=5; K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='auto'
M,S,R = C.make(A,'')
kap0,C21,b1 = R.kappa(acb(0))
print('n=5: kappa0', kap0.real.str(10,radius=False), 'b1', b1.str(8,radius=False), ' S0', S.S0.str(15,radius=False))
prev=None; out=[]
for x in np.arange(-0.6, 8.01, 0.05):
    e = R.E(acb(arb(float(x)))).real.mid()
    sg = 1 if float(e)>0 else -1
    if prev is not None and sg!=prev[1]: out.append((round(prev[0],3), round(float(x),3)))
    prev=(float(x),sg)
print('n=5 sign changes of E on the real axis between:', out)
