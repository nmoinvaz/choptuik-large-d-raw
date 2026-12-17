# read-only: final state minus built start, and the 6th difference of the built starts, for W58..W66 (kept plan era)
import numpy as np, glob, re, math, json
M=320; K=22
def load(p):
    z=np.load(p,allow_pickle=True); return z['zh']+z['zl']
fin={}; sta={}
for n in range(55,68):
    w=n-1
    f=[p for p in glob.glob(f"W{w}/nh*_M320.npz") if "ckpt" not in p and "wc_" not in p and "fail" not in p and "first" not in p]
    s=glob.glob(f"W{w}/build/nh*wbs_D*_M320.npz")
    if len(f)==1: fin[n]=load(f[0])
    if len(s)==1: sta[n]=load(s[0])
print("have final",sorted(fin),"\nhave start",sorted(sta))
n6p=2*M+4*M*6; n6m=n6p+M; c0=M
print("n   |final-start| max:  node6.p  node6.m  c0   |dDelta|    (Delta_final - Delta_start)")
for n in sorted(sta):
    if n in fin:
        d=fin[n]-sta[n]
        print(f"{n}  {np.abs(d[n6p:n6p+M]).max():.2e} {np.abs(d[n6m:n6m+M]).max():.2e} {np.abs(d[c0:c0+M]).max():.2e}  {d[-1]: .3e}")
coef=np.array([(-1)**j*math.comb(6,3+j) for j in range(-3,4)],float)
print("d6 of start vs final, node6.p (grid max) and Delta, centres with all 7 points present")
for cen in range(58,65):
    if all(cen+j in sta and cen+j in fin for j in range(-3,4)):
        ds=sum(coef[j+3]*sta[cen+j][n6p:n6p+M] for j in range(-3,4)); df=sum(coef[j+3]*fin[cen+j][n6p:n6p+M] for j in range(-3,4))
        Ds=sum(coef[j+3]*sta[cen+j][-1] for j in range(-3,4)); Df=sum(coef[j+3]*fin[cen+j][-1] for j in range(-3,4))
        print(f"centre {cen}: node6.p d6 start {np.abs(ds).max():.2e} final {np.abs(df).max():.2e}; Delta d6 start {Ds: .2e} final {Df: .2e}")
