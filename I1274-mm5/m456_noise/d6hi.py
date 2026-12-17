# read-only: 6th difference in D of the stored kept states, per block group and harmonic band; no solver run
import numpy as np, glob, json, re, math
M=320; K=22
def blocks():
    out=[("p1",0,1),("c0",M,0)]
    for i in range(K):
        for j,(f,par) in enumerate((("p",1),("m",1),("a",0),("c",0))):
            out.append((f"n{i}.{f}",2*M+4*M*i+j*M,par))
    out+= [("m_h",2*M+4*M*K,1),("a_h",3*M+4*M*K,0)]
    return out
B=blocks()
def band(x,par,lo,hi):
    n=np.fft.fftfreq(len(x))*len(x)
    ph=np.exp(-1j*np.pi*np.arange(len(x))/len(x)) if par else 1.0
    k=np.abs(2*n+par)
    keep=(k>=lo)&(k<hi)
    return np.real(np.fft.ifft(np.fft.fft(x*ph)*keep)*(np.conj(ph) if par else 1.0))
st={}
for p in glob.glob("W*/nh*_M320.npz"):
    if "ckpt" in p or "wc_" in p or "_r5" in p: continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    z=np.load(p,allow_pickle=True); st[n]=z['zh']+z['zl']
ns=sorted(st); assert ns==list(range(42,68)),ns
coef=[(-1)**j*math.comb(6,3+j) for j in range(-3,4)]
groups={"horizon m_h,a_h":lambda nm:nm in("m_h","a_h"),"c0":lambda nm:nm=="c0",
 "nodes 0-9":lambda nm:nm.startswith("n") and int(nm[1:].split('.')[0])<10,
 "nodes 10-19":lambda nm:nm.startswith("n") and 10<=int(nm[1:].split('.')[0])<20,
 "nodes 20-21":lambda nm:nm.startswith("n") and int(nm[1:].split('.')[0])>=20}
bands=[("k<100",0,100),("100-200",100,200),("k>=200",200,10**6)]
centers=list(range(56,65))
print("max-norm of the 6th difference in D of the band-filtered blocks (centre point), and the block that peaks")
for g,sel in groups.items():
    for bn,lo,hi in bands:
        vals=[]
        for c in centers:
            best=(0,"")
            for name,start,par in B:
                if name=="p1" or not sel(name): continue
                v=sum(cf*band(st[c+j][start:start+M],par,lo,hi) for cf,j in zip(coef,range(-3,4)))
                a=np.abs(v).max()
                if a>best[0]: best=(a,name)
            vals.append(best)
        print(f"{g:16s} {bn:8s} "+" ".join(f"{b[0]:.1e}" for b in vals), "peak", vals[-1][1])
print("centres",centers)
