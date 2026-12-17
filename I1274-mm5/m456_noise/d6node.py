# read-only: 6th difference in D of each node block in grid space (kept states), by node and field, at several centres
import numpy as np, glob, re, math
M=320; K=22
st={}
for p in glob.glob("W*/nh*_M320.npz"):
    if "ckpt" in p or "wc_" in p or "_r5" in p or "fail" in p or "first" in p: continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    z=np.load(p,allow_pickle=True); st[n]=z['zh']+z['zl']
coef=np.array([(-1)**j*math.comb(6,3+j) for j in range(-3,4)],float)
def d6(cen,s0): return sum(coef[j+3]*st[cen+j][s0:s0+M] for j in range(-3,4))
print("max|d6| in grid space, by node (rows) and field p,m,a,c; centre points 50, 58, 64")
for cen in (50,58,64):
    print("centre",cen)
    for i in range(K):
        vals=[]
        for j in range(4):
            s0=2*M+4*M*i+j*M
            vals.append(np.abs(d6(cen,s0)).max())
        print(f"  node {i:2d}: "+"  ".join(f"{v:.1e}" for v in vals))
    print("  c0:",f"{np.abs(d6(cen,M)).max():.1e}","p1:",f"{np.abs(d6(cen,0)).max():.1e}","m_h:",f"{np.abs(d6(cen,2*M+4*M*K)).max():.1e}","a_h:",f"{np.abs(d6(cen,3*M+4*M*K)).max():.1e}","Delta:",f"{abs(d6(cen,0)[0]*0+sum(coef[j+3]*st[cen+j][-1] for j in range(-3,4))):.1e}")
