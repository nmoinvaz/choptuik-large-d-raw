# read-only: complex harmonic coefficients of a node block versus D (kept states W41..W66)
import numpy as np, glob, re, json, sys
M=320; K=22
def start(name):
    if name=="c0": return M,0
    i,f=name[1:].split('.'); j={"p":0,"m":1,"a":2,"c":3}[f]
    return 2*M+4*M*int(i)+j*M,(1 if f in "pm" else 0)
st={}
for p in glob.glob("W*/nh*_M320.npz"):
    if "ckpt" in p or "wc_" in p or "_r5" in p: continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    z=np.load(p,allow_pickle=True); st[n]=z['zh']+z['zl']
ns=sorted(st)
th=np.pi*np.arange(M)/M
for name in sys.argv[1:]:
    s0,par=start(name)
    for k in (par+99-(99%2 if par==0 else 0) , 201 if par else 200, 299 if par else 300):
        k=int(k)
        if (k%2)!=par: k+=1
        c=np.array([ (2/M)*np.sum(st[n][s0:s0+M]*np.exp(-1j*k*th)) for n in ns])
        ph=np.unwrap(np.angle(c)); dph=np.diff(ph)
        print(f"{name} k={k}: |c| first/last {abs(c[0]):.3e} {abs(c[-1]):.3e}; dphase/pt mean {dph.mean(): .4f} sd {dph.std():.4f}; |c| d1 rel sd {np.std(np.diff(abs(c)))/abs(c).mean():.2e}")
        print("   dphase per point:", " ".join(f"{x:.2f}" for x in dph[-12:]))
