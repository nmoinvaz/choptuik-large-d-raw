import sys, time; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import euler_radial_checks as C, euler_radial_E as E
from flint import arb, acb
class A: K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='3.5'
M,S,R = C.make(A,'')
prev=None; out=[]
import numpy as np
for x in np.arange(-0.5, 8.01, 0.05):
    e = R.E(acb(arb(float(x)))).real.mid()
    sg = 1 if float(e)>0 else -1
    if prev is not None and sg!=prev[1]: out.append((round(prev[0],3), round(float(x),3)))
    prev=(float(x),sg)
print('sign changes of E on the real axis between:', out)
