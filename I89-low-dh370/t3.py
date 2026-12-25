import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
r=41/1024
Y,Z,w,e,s = ls.load_u('/home/nathan/Source/out-89low/states/u_13_90_200.npz', r)
b = ls.Basis(e, w, Y.shape[0], s.L, r=r)
Yn,(E,c,Zn,P)=ls.phi(b,Y)
n=lambda F: ls.wnorm(F,1.0)
e1=b.e1
Y1 = Y + e1 * b.up(b.mul(E, Y)); Z1 = e * b.up(Z + e1 * b.up(b.mul(E, Z))); R1 = e1 * b.up(P - 2 * E)
for k,F in dict(c=c,Y=Y,Z=Z,E=E,P=P,W=b.mul(c,Y),G=b.mul(c,Zn),Y1=Y1,Z1=Z1,R1=R1).items(): print(k, n(F))
print('c power 0..4 norms', [round(np.abs(c[j]).sum(),4) for j in range(5)])
print('E power 0..4 norms', [round(np.abs(E[j]).sum(),4) for j in range(5)])
print('Y0 harmonic', np.round(np.abs(Y[0]),4))
