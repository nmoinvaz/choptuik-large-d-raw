import sys; sys.path.insert(0,'/home/sprite/wac75/solver/harmony/implosion')
import numpy as np
import euler_radial_colloc as CO, euler_radial_checks as C
class Args: K=60; prec=240; xi_m='0.5'; xi_c='0.2'; delta='0.04'; frac=0.2; S0_guess='3.5'
M,S,R = C.make(Args,'')
prof = CO.Profile(S); al=float(M.al.mid()); q=float(M.q.mid())
for N in (40,60,80,100):
    w = CO.eigs(prof,N,al,q)
    w = w[(np.abs(w)<3)]
    w = w[np.argsort(-w.real)]
    print('N',N,' '.join('%.6f%+.6fj'%(z.real,z.imag) for z in w if z.real>-1.2))
