import numpy as np, sys
sys.path.insert(0,'/home/sprite/outshiftrev/scratch')
import bg as B
def build(bgd,J,Mh,cls='odd'):
    L=bgd['L']; w=bgd['w']; rho=bgd['rho']
    Y,c=B.cseries(bgd)           # unscaled u^j coefficients, harmonic index mu+L
    mus=np.array([m for m in range(-Mh,Mh+1) if (m%2==(1 if cls=='odd' else 0))]); H=len(mus)
    # scaled variable: u = rho*v, coefficient of v^j ; c scaled c_j rho^j
    cs=c*rho**np.arange(c.shape[0])[:,None]
    idx=lambda j,h: j*H+h
    n=(J+1)*H
    Cm=np.zeros((J+1,H,H),complex)   # Cm[d] = multiplication by v^d coefficient of c, harmonic Toeplitz
    for d in range(J+1):
        for a,ma in enumerate(mus):
            for b,mb in enumerate(mus):
                dd=ma-mb
                if abs(dd)<=L: Cm[d,a,b]=cs[d,L+dd]
    # multiplication operator Cmul on (J+1)*H vector (truncate j<=J)
    Cmul=np.zeros((n,n),complex)
    for j in range(J+1):
        for i in range(j+1): Cmul[j*H:(j+1)*H,i*H:(i+1)*H]=Cm[j-i]
    # d/du in scaled variable: (U_u)_j = (j+1) U_{j+1}/rho
    Dv=np.zeros((n,n))
    for j in range(J): Dv[j*H:(j+1)*H,(j+1)*H:(j+2)*H]=(j+1)/rho*np.eye(H)
    diag=np.array([1j*mus[h]*w+2*j for j in range(J+1) for h in range(H)])
    S=n; A=np.zeros((2*n,2*n),complex)
    A[:n,:n]=-np.diag(diag); A[:n,n:]=Cmul
    A[n:,n:]=-np.diag(diag+1); A[n:,:n]=2*Cmul@Dv
    return A,mus
if __name__=='__main__':
    bgd=B.load(sys.argv[1]); J=int(sys.argv[2]); Mh=int(sys.argv[3])
    A,mus=build(bgd,J,Mh); ev=np.linalg.eigvals(A)
    sel=ev[(ev.real>-3.2)&(abs(ev.imag)<2.5)]; sel=sel[np.argsort(-sel.real)]
    print(bgd['w'],len(ev))
    for z in sel[:20]: print(f"{z.real:+.8f} {z.imag:+.8f}")
