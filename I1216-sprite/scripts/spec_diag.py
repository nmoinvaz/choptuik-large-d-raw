import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1216/scripts')
from spectra import load, dft_ld
meta, z = load(sys.argv[1]); M = meta['M']; nodes = meta['nodes']
print(meta['D'], M)
for x in [0.005, 0.02, 0.1, 0.23, 0.5]:
    b = min(range(len(nodes)), key=lambda i: abs(nodes[i]-x)); base = 2*M+4*M*b
    for fi,(name,odd) in enumerate([('p',True),('m',True),('a',False),('c',False)]):
        f = z[base+fi*M: base+(fi+1)*M]
        for tw in ([True,False] if odd else [False]):
            if odd:
                j=np.arange(M,dtype=np.longdouble); g=f*(np.exp(-1j*np.pi*j/M) if tw else 1)
                k=np.arange(M,dtype=np.longdouble); c=np.abs(np.exp(-2j*np.pi*np.outer(k,j)/M)@g/M)
            else:
                c=np.abs(dft_ld(f,False))
            c=c[:M//2]; s=c[1:].max()
            print(f"x={nodes[b]:<6} {name} twist={int(tw)} " + " ".join(f"{float(c[k]/s):.1e}" for k in (1,3,5,10,20,40,80,120,159)))
