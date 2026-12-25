import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'
for D in ['200','100']:
  for r in [41/1024, 0.05, 0.06, 0.07]:
    Y,Z,w,e,s = ls.load_u(f%D, r)
    b = ls.Basis(e, w, Y.shape[0], s.L, r=r)
    Yn,(E,c,Zn,P)=ls.phi(b,Y)
    op,h = ls.op_u(b,Y,Zn,E,c,P,r,66)
    print(D, round(r,4), 'Op', round(op,3), 'h(J=66)', round(h,4), '55e-ish e*Op', round(e*op,4), 'e', e, 'max|c| torus-ish', np.abs(c).sum(1).max())
