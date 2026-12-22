import sys; sys.path.insert(0,'solver/lit_gaps_dss')
import slaving_bound as sb, numpy as np
M=32; De=sb.dmat_even(M); n1=247.0; om=3.7; q0=0.37
L=om*De-(n1+q0)*np.eye(M); Li=np.linalg.inv(L)
F,Fi,ell=sb.dft_mats(M); A=F@Li@Fi
d=np.diag(A); print(np.abs(A-np.diag(d)).max(), 1/(n1+q0), np.abs(d).max(), np.abs(d).argmax(), sb.l1opnorm(Li,M,0.0), sb.l1opnorm(Li,M,1.0))
print(np.abs(d)[:5], np.abs(d)[-5:])
