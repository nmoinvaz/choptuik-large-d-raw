# read-only: per point, d6 of Delta / c0 / node-6 p against the chart margin of the state (kept states)
import numpy as np, glob, re, json, math
M=320; K=22
st={}; meta={}
for p in glob.glob("W*/nh*_M320.npz"):
    if any(s in p for s in ("ckpt","wc_","_r5","fail","first")): continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    z=np.load(p,allow_pickle=True); st[n]=z['zh']+z['zl']; meta[n]=json.loads(str(z['meta'].item()))
coef=np.array([(-1)**j*math.comb(6,3+j) for j in range(-3,4)],float)
n6p=2*M+4*M*6
print("trail  centre  margin(centre)  gap(centre)    d6 Delta     d6 c0 max    d6 n6.p max   d6 n21.m max")
for tr in range(51,68):
    cen=tr-3
    if not all(cen+j in st for j in range(-3,4)): continue
    d6=lambda s0,w=M: sum(coef[j+3]*st[cen+j][s0:s0+w] for j in range(-3,4))
    dm=meta[cen]["design"]["model"]
    print(f"{tr:4d}  {cen:4d}   {dm['margin']:.3e}  {dm['gap']:.5f}   {sum(coef[j+3]*st[cen+j][-1] for j in range(-3,4)): .2e}  {np.abs(d6(M)).max():.2e}   {np.abs(d6(n6p)).max():.2e}    {np.abs(d6(2*M+4*M*21+M)).max():.2e}")
