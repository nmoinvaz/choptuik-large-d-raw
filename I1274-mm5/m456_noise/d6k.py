# read-only: 6th difference in D of each complex harmonic coefficient (kept states W41..W66), where it peaks in k
import numpy as np, glob, re, math, sys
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
coef=np.array([(-1)**j*math.comb(6,3+j) for j in range(-3,4)],float)
th=np.pi*np.arange(M)/M
for name in sys.argv[1:]:
    s0,par=start(name)
    ks=np.arange(par,M,2)
    E=np.exp(-1j*np.outer(ks,th))*(2/M)
    C={n:E@st[n][s0:s0+M] for n in st}
    for cen in (58,61,64):
        d6=sum(coef[j+3]*C[cen+j] for j in range(-3,4))
        a=np.abs(C[cen])
        r=np.abs(d6)/np.maximum(a,1e-300)
        top=np.argsort(np.abs(d6))[::-1][:4]
        print(f"{name} centre {cen}: max|d6| {np.abs(d6).max():.2e} at k={ks[np.argmax(np.abs(d6))]}; "+"; ".join(f"k{ks[t]} d6 {abs(d6[t]):.1e} |c| {a[t]:.1e}" for t in top[:3]))
        bins=[(0,60),(60,120),(120,200),(200,280),(280,320)]
        print("    max|d6| by k band: "+"  ".join(f"{lo}-{hi}: {np.abs(d6[(ks>=lo)&(ks<hi)]).max():.1e}" for lo,hi in bins))
