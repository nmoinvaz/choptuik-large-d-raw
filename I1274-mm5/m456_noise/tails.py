# read-only: harmonic tails of the stored walk states, per block family; no solver run
import numpy as np, glob, json, re, sys
M=320; K=22
def blocks():
    out=[("p1",0,1),("c0",M,0)]
    for i in range(K):
        for j,(f,par) in enumerate((("p",1),("m",1),("a",0),("c",0))):
            out.append((f"n{i}.{f}",2*M+4*M*i+j*M,par))
    out+= [("m_h",2*M+4*M*K,1),("a_h",3*M+4*M*K,0)]
    return out
B=blocks()
th=np.pi*np.arange(M)/M
mats={}
for par in (0,1):
    ks=np.arange(par,M,2)
    C=np.cos(np.outer(ks,th)); S=np.sin(np.outer(ks,th))
    w=np.where(ks==0,1.0,2.0)/M
    mats[par]=(ks,C*w[:,None],S*(2.0/M))
def amp(f,par):
    ks,C,S=mats[par]
    a=C@f; b=S@f
    return ks,np.hypot(a,b)
files=sorted(glob.glob("W*/nh*_M320.npz"))
rows=[]
for p in files:
    if "ckpt" in p or "wc_" in p: continue
    folder=p.split('/')[0]
    m=re.match(r"W(\d+)(_r5)?$",folder)
    if not m: continue
    n=int(m.group(1))+1; tag="r" if m.group(2) else ""
    if n<42: continue
    z=np.load(p,allow_pickle=True); zv=z['zh']+z['zl']
    meta=json.loads(str(z['meta'].item()))
    best={}
    for name,start,par in B:
        if name=="p1": continue
        ks,A=amp(zv[start:start+M],par)
        for lo,hi in ((100,120),(200,220),(296,320)):
            sel=(ks>=lo)&(ks<hi)
            v=A[sel].max()
            if v>best.get((lo,hi),(0,""))[0]: best[(lo,hi)]=(v,name)
    rows.append((n,tag,meta['D'],best))
rows.sort(key=lambda r:(r[0],r[1]))
for n,tag,D,best in rows:
    print(f"pt {n}{tag:1s} D {D:.8f}  "+"  ".join(f"k{lo}-{hi}: {best[(lo,hi)][0]:.2e} {best[(lo,hi)][1]}" for (lo,hi) in ((100,120),(200,220),(296,320))))
