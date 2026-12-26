import numpy as np, sys
sys.path.insert(0,'/home/sprite/outshiftrev/scratch')
import bg as B
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N); c=np.hstack([2,np.ones(N-1),2])*(-1)**np.arange(N+1)
    X=np.tile(x,(N+1,1)).T; dX=X-X.T; Dm=np.outer(c,1/c)/(dX+np.eye(N+1)); Dm-=np.diag(Dm.sum(1)); return Dm,x
def build(bgd,N,Mh,umax,cls='odd'):
    L=bgd['L']; w=bgd['w']
    Y,c=B.cseries(bgd)
    Dm,x=cheb(N); u=umax*(1-x)/2   # u=0 at last node? x=-1 -> u=umax; reverse
    # order nodes so u increasing: x from 1..-1 gives u 0..umax
    Du=-2/umax*Dm   # d/du
    mus=np.array([m for m in range(-Mh,Mh+1) if (m%2==(1 if cls=='odd' else 0))])
    H=len(mus); n1=N+1
    cc=np.zeros((n1,2*L+1),complex)
    for j in range(c.shape[0]): cc+=np.outer(u**j,c[j])
    # block build: index (k,h) -> k*H+h
    Cm=np.zeros((n1,H,H),complex)
    for a,ma in enumerate(mus):
        for b,mb in enumerate(mus):
            d=ma-mb
            if abs(d)<=L: Cm[:,a,b]=cc[:,L+d]
    I=np.eye(n1); Ih=np.eye(H)
    imuw=1j*np.kron(I,np.diag(mus*w))
    T2=np.kron(2*np.diag(u)@Du,Ih)
    Cblk=np.zeros((n1*H,n1*H),complex)
    for k in range(n1): Cblk[k*H:(k+1)*H,k*H:(k+1)*H]=Cm[k]
    Dub=np.kron(Du,Ih)
    A=np.zeros((2*n1*H,2*n1*H),complex)
    S=n1*H
    A[:S,:S]=-(imuw+T2); A[:S,S:]=Cblk
    A[S:,S:]=-(np.eye(S)+imuw+T2); A[S:,:S]=2*Cblk@Dub
    return A
if __name__=='__main__':
    bgd=B.load(sys.argv[1]); N=int(sys.argv[2]); Mh=int(sys.argv[3]); um=float(sys.argv[4])
    A=build(bgd,N,Mh,um); ev=np.linalg.eigvals(A)
    sel=ev[(ev.real>-3.2)&(abs(ev.imag)<2.5)]
    sel=sel[np.argsort(-sel.real)]
    print(bgd['w'],len(ev)); 
    for z in sel[:20]: print(f"{z.real:+.8f} {z.imag:+.8f}")
