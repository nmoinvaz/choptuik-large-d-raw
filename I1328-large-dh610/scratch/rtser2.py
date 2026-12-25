from rtser import *
import tail; tail.ctx.prec=300
def start(path, H, J, rho, J0):
    """the state's center data cut to H harmonics, marched forward to order J0 in the Galerkin system; zero above"""
    D,M,z=tail.read(path); D=float(D); s=Ser(D,H,J,rho); x=np.zeros(s.n); th=2*np.pi*np.arange(M)/M
    for i,od in ((0,0),(1,0),(2,1)):
        f=s.fr[od]; B=np.column_stack([np.ones(M) if v==0 else (np.cos if (j%2==(0 if od else 1)) else np.sin)(v*th) for j,v in enumerate(f)])
        x[np.arange(s.m)[s.sl[i]]]=np.where(f==0,1,2)[:,None]*B.T/M@np.array([float(v) for v in z[i*M:(i+1)*M]])
    x[-1]=1/float(z[-1]); s.ph=x[2*s.n0],x[2*s.n0+1]
    sc=np.concatenate([s.fr[0],s.fr[0],s.fr[1]])
    for q in range(J0):
        s1=Ser(D,H,q+1,rho); y=np.append(x[:s.m*(q+2)],x[-1]); y[s.m*(q+1):-1]=0; s1.ph=s.ph; r=s1.res(y,False)[0][q*s.m:(q+1)*s.m]; k=2*q+1
        x[(q+1)*s.m:(q+2)*s.m]=-r*(1+rho*(sc*x[-1])**2/(k*(k+1)))
    return s,x
if __name__=='__main__':
    for H in (4,6,8,10):
        s,x=start(sys.argv[1],H,24,1.,24); X=np.abs(x[:-1].reshape(25,-1)); print('H',H,'orders at the cone d2',' '.join('%.0e'%v for v in X[:,s.sl[0]].max(1)[::2]),'\n     d4',' '.join('%.0e'%v for v in X[:,s.sl[2]].max(1)[::2]))
