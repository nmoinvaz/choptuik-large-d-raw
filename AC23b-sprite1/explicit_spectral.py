"""Independent check of the explicit profile's eigenvalues: Galerkin in L^2(w), w = x^(D+1) (a + x^2)^2 exp(-x^2/2) (a = D - 2;
the weight of psi'' + (D+1)/x psi' + (S0 - 1) x psi' with S0 = 4/(a + x^2)), basis L_k^(D/2)(x^2/2), k < K, quadrature Gauss-Legendre on
[0, 16]. Generalized eigenproblem  A c = 2 lam B c,  A = -int w phi_j' phi_k' + int w V phi_j phi_k,  B = int w phi_j phi_k.
Shares with ks_det.py only the formula of the profile. K = 24, 32, 40 are compared."""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_genlaguerre
from scipy.linalg import eigh
def eigs(D, K, nq=6000, L=16.0):
    a = D - 2.0
    t, wq = leggauss(nq)
    x = 0.5*L*(t + 1); wq = 0.5*L*wq
    S0 = 4/(a + x*x); dS0 = -8*x/(a + x*x)**2
    V = 2*D*S0 + x*dS0 - 2
    w = x**(D + 1)*(a + x*x)**2*np.exp(-x*x/2)
    al = D/2.0
    u = x*x/2
    Phi = np.array([eval_genlaguerre(k, al, u) for k in range(K)])
    # d/dx L_k^(al)(u) = -L_{k-1}^(al+1)(u) * x
    dPhi = np.array([(-eval_genlaguerre(k - 1, al + 1, u)*x if k > 0 else 0*x) for k in range(K)])
    B = (Phi*(w*wq))@Phi.T
    A = -(dPhi*(w*wq))@dPhi.T + (Phi*(w*wq*V))@Phi.T
    ev = eigh(A, B, eigvals_only=True)
    return np.sort(ev/2)[::-1]
for D in (3, 4, 6, 8):
    for K in (24, 32, 40):
        e = eigs(D, K)
        print('D', D, 'K', K, 'largest lam:', np.array2string(e[:5], precision=10))
