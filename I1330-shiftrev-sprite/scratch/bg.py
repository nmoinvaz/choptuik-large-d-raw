import numpy as np
def load(path):
    z=np.load(path); M,J,rho=int(z['M']),int(z['J']),float(z['rho']); x=z['x']
    L=M+1; K=len([m for m in range(1,L+1) if m%2==1]); n=2*K*(J+1)
    P=x[:n].reshape(J+1,K,2); w=float(x[n])
    mus=np.arange(1,2*K,2)
    D=np.zeros((J+1,2*L+1),complex)  # harmonic index mu+L
    for k,m in enumerate(mus):
        D[:,L+m]=P[:,k,0]+1j*P[:,k,1]; D[:,L-m]=P[:,k,0]-1j*P[:,k,1]
    return dict(M=M,J=J,rho=rho,w=w,L=L,D=D)
def cseries(bg):
    # Y(theta,u)=sum_j D_j (u/rho)^j e^{i mu theta};  c=exp(1/4 int Y^2 du)
    D=bg['D']; J=bg['J']; rho=bg['rho']; L=bg['L']; Nh=2*L+1
    # use coefficients in u^j (unscaled): Y_j = D_j / rho^j
    Y=D/ rho**np.arange(J+1)[:,None]
    def hconv(a,b):  # convolution in harmonic, truncated to |mu|<=L
        out=np.zeros(Nh,complex)
        full=np.convolve(a,b); out=full[L:L+Nh]
        return out
    q=np.zeros((J+1,Nh),complex)
    for j in range(J+1):
        for i in range(j+1): q[j]+=hconv(Y[i],Y[j-i])
    c=np.zeros((J+2,Nh),complex); c[0,L]=1
    for j in range(J+1):
        acc=np.zeros(Nh,complex)
        for i in range(j+1): acc+=hconv(c[i],q[j-i])
        c[j+1]=acc/4/(j+1)
    return Y,c
if __name__=='__main__':
    bg=load('/home/sprite/outshiftrev/states/second_inf.npz'); print(bg['w'],2*np.pi/bg['w'])
    Y,c=cseries(bg); print(abs(c[:6,bg['L']]) , abs(Y[0]).max())

def check_bg(bg):
    Y,c=cseries(bg); J=bg['J']; L=bg['L']; Nh=2*L+1; w=bg['w']; mu=np.arange(-L,L+1)
    cv=lambda a,b: np.convolve(a,b)[L:L+Nh]
    cY=np.array([sum(cv(c[i],Y[j-i]) for i in range(j+1)) for j in range(J+2)]) if False else None
    cY=np.zeros((J+1,Nh),complex)
    for j in range(J+1):
        for i in range(j+1): cY[j]+=cv(c[i],Y[j-i])
    Z=np.zeros((J,Nh),complex)
    for j in range(J):
        Z[j]=2*(j+1)*cY[j+1]/(1j*mu*w+2*j+2)
    res=[]
    for j in range(J-1):
        cZ=sum(cv(c[i],Z[j-i]) for i in range(j+1))
        r=(1j*mu*w+2*j+1)*Y[j]-cZ
        sel=np.abs(mu)<=bg['M']-4
        res.append(abs(r[sel]).max()*bg['rho']**j)
    return res
