import sys,time,os
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv"))
import numpy as np
from scipy.linalg import expm
def load_ms(direct=True):
    sys.argv=["mode_second.py","","none"]+(["--direct"] if direct else [])
    import mode_second as ms
    return ms
def matrices(ms,F,J,N):
    Lam=ms.lam_nu(F,J,N); n=J+1; s=np.concatenate([np.ones(n),np.sqrt(2*(np.arange(n)+1)/F["rho"])])
    C=np.zeros((2*N+1,2*n,2*n),complex)
    for r in range(2):
        for c in range(2): C[:,r*n:(r+1)*n,c*n:(c+1)*n]=np.moveaxis(Lam[r,c],-1,0)
    return C*s[None,None,:]/s[None,:,None], np.concatenate([2.0*np.arange(n)+1,2.0*np.arange(n)+2]), s
def Afun(C,D,om):
    nus=np.arange(len(C))-len(C)//2
    return lambda th:(np.tensordot(np.exp(1j*nus*th),C,axes=(0,0))-np.diag(D))/om
def step(A,h,t0):
    g=np.sqrt(3)/6; a,b=A(t0+(0.5-g)*h),A(t0+(0.5+g)*h)
    return expm(h/2*(a+b)+np.sqrt(3)/12*h*h*(b@a-a@b))
def monodromy(A,K):
    h=np.pi/K; M=np.eye(A(0.0).shape[0],dtype=complex)
    for k in range(K): M=step(A,h,k*h)@M
    return M
