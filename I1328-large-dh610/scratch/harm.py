import sys,os
sys.path.insert(0,'/home/nathan/Source/choptuik-1328d/solver/rt')
from rt_shoot import read
import numpy as np
def sp(r,odd):
    M=len(r); ph=np.exp(-1j*np.pi*np.arange(M)/M) if odd else 1
    G=np.abs(np.fft.fft(r*ph))/M; k=np.fft.fftfreq(M,1/M)+(0.5 if odd else 0)
    H={}
    for kk,g in zip(np.abs(k),G): H[kk]=max(H.get(kk,0),g)
    return H
F="w s2 d2 s3 d3 s4 d4".split()
for p in sys.argv[1:]:
    h,z=read(p); z=z.sum(0); M=h['M']; N=h['nodes']
    print(os.path.basename(p),'D',h['D'],'M',M,'mu %.6f 2/mu %.2f'%(z[-1],2/z[-1]))
    lab=[('c','d2'),('c','d3'),('c','d4')]+[(x,f) for x in N for f in F]+[('1','p2'),('1','m2'),('1','m3'),('1','m4')]
    for i,(x,f) in enumerate(lab):
        if x in ('c','1',N[0],N[3],N[-1]):
            H=sp(z[i*M:i*M+M],f in('s4','d4','m4'))
            ks=[k for k in sorted(H) if (k<=2 or int(k)%2==0) and k<=16]
            print(f'{x!s:5}{f:3}',' '.join(f'{H[k]:.0e}' for k in ks))
