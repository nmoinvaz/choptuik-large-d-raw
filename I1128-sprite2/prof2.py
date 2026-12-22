import sys; sys.path.insert(0,'solver/lit_gaps_dss')
import slaving_bound as sb, numpy as np
M=32; De=sb.dmat_even(M); print("symbol err",sb.deriv_symbol_err(De,M))
F,Fi,ell=sb.dft_mats(M); A=F@De@Fi
print(np.abs(A-np.diag(np.diag(A))).max(), np.round(np.diag(A)[:6],4), np.round(np.diag(A)[M//2-2:M//2+3],4))
print(np.abs(F@Fi-np.eye(M)).max())
