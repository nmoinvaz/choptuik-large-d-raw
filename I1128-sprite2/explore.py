import numpy as np, json, glob, os, sys
def load(f):
    z=np.load(f,allow_pickle=False); meta=json.loads(str(z['meta']))
    parts=[k for k in ("zh","zl","z2","z3","z4","z5","z6","z7") if k in z.files]
    y=sum(z[k].astype(float) for k in parts)
    return meta,y
full=lambda f,odd: np.concatenate([f,-f if odd else f])
for f in sorted(glob.glob(os.path.expanduser('~/states/*.npz')),key=lambda s:json.loads(str(np.load(s)['meta']))['D']):
    meta,y=load(f); M=meta['M']; nodes=meta['nodes']; D=meta['D']; n=D-2; K=len(nodes)
    print("D",D,"M",M,"Delta",y[-1])
    for i,x in enumerate(nodes):
        o=2*M+3*M*i
        p,m,c=(y[o+j*M:o+(j+1)*M] for j in range(3))
        q=((x-c)*p*p+(x+c)*m*m)/x
        print("  x %.3f c[%.4f,%.4f] p[%.3e,%.3e] m[%.3e,%.3e] q[%.3e,%.3e] (n-1)=%.0f qmin/(n-1)=%.2e"%(x,c.min(),c.max(),p.min(),p.max(),m.min(),m.max(),q.min(),q.max(),n-1,q.min()/(n-1)))
    o=2*M+3*M*K; mh=y[o:o+M]; print("  mh",mh.min(),mh.max(),"q_h",(2*mh**2).max())
