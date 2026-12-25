import sys; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
r=0.041
Y,Z,w,e,s = ls.load_u('/home/nathan/Source/out-89low/states/u_13_90_200.npz', r)
b = ls.Basis(e, w, Y.shape[0], (Y.shape[1]-1)//2, r=r)
Yn, (E,c,Zn,P) = ls.phi(b, Y)
print('Y - Phi(Y) max', np.abs(Yn-Y).max(), 'Y max', np.abs(Y).max())
print('Z state vs B(cY) max diff', np.abs(Zn-Z).max(), np.abs(Z).max())
print('Z[1:] vs Zn[:-1]', np.abs(Zn[:-1]-Z[1:]).max())
d=np.abs(Zn-Z); i=np.unravel_index(d.argmax(), d.shape); print('Z diff at', i, 'mu', i[1]-14)
print('by power', np.abs(Yn-Y).max(1)[:8], np.abs(Yn-Y).max(1)[40:44])
print('by mu', np.round(np.log10(np.abs(Yn-Y).max(0)+1e-30),1))
print('Y by mu', np.round(np.log10(np.abs(Y).max(0)+1e-30),1))
