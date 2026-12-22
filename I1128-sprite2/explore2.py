import numpy as np, json, glob, os, sys
sys.path.insert(0,'.')
def load(f):
    z=np.load(f,allow_pickle=False); meta=json.loads(str(z['meta']))
    parts=[k for k in ("zh","zl","z2","z3","z4","z5","z6","z7") if k in z.files]
    return meta,sum(z[k].astype(float) for k in parts)
def De(M):
    N=2*M; D=np.zeros((M,M))
    for i in range(M):
        for j in range(M):
            for jj in (j,j+M):
                if jj!=i: D[i,j]+=0.5*(-1)**(i-jj)/np.tan((i-jj)*np.pi/N)
    return D
mut=len(sys.argv)>1 and sys.argv[1]=='flux'
for f in sorted(glob.glob(os.path.expanduser('~/states/*.npz')),key=lambda s:json.loads(str(np.load(s)['meta']))['D']):
    meta,y=load(f); M=meta['M']; nodes=meta['nodes']; D=meta['D']; n1=D-3; K=len(nodes); om=2*np.pi/y[-1]; d=De(M)
    xs=[];F=[];lc=[]
    for i,x in enumerate(nodes):
        o=2*M+3*M*i; p,m,c=(y[o+j*M:o+(j+1)*M] for j in range(3))
        q=((x+c)*p*p+(x-c)*m*m)/x if mut else ((x-c)*p*p+(x+c)*m*m)/x
        u=np.linalg.solve(om*d-np.diag(n1+q),q); B=1+u
        xs.append(x); F.append(-n1*u/B/x); lc.append(np.log(c))
    o=2*M+3*M*K; mh=y[o:o+M]; q=2*mh*mh; u=np.linalg.solve(om*d-np.diag(n1+q),q); B=1+u
    xs.append(1.0); F.append(-n1*u/B/1.0)
    xs=np.array(xs); F=np.array(F)
    # integrate degree-5 interpolant from x_i to 1
    res=[]
    for i in range(K):
        s=np.zeros(M)
        for th in range(M):
            P=np.polynomial.polynomial.polyfit(xs,F[:,th],len(xs)-1)
            I=np.polynomial.polynomial.polyint(P)
            s[th]=np.polynomial.polynomial.polyval(1.0,I)-np.polynomial.polynomial.polyval(xs[i],I)
        r=lc[i]+s   # ln c_i + int_{x_i}^1 f dx should be 0 (ln c(1)=0, d ln c/dx = f)
        res.append((np.abs(r).max(), np.abs(lc[i]).max()))
    print("D",D,["%.1e/%.1e"%t for t in res], "mut" if mut else "")
