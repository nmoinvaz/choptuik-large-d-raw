import numpy as np, json
from hpkernel.driver import resample_z_numpy
P="/Users/nathan/Source/choptuik-large-d-raw-push/"
S=P+"I945-win2/leg/states/"
def ld(p):
    d=np.load(p,allow_pickle=True); return np.asarray(d["zh"]),np.asarray(d["zl"])
K=21
par=["odd","even"]+["odd","odd","even","even"]*K+["odd","even"]
def spec(z,M):
    out=[]
    for j in range(4*(K+1)):
        f=z[j*M:(j+1)*M]; s=-1.0 if par[j]=="odd" else 1.0
        out.append(np.abs(np.fft.rfft(np.concatenate([f,s*f])))[::1]/M)
    return np.array(out)
za,_=ld(S+"lowD343_D3.043150_M320.npz"); zb,_=ld(S+"lowD343_D3.043150_M384.npz")
r,_=resample_z_numpy(za,320,384,K)
d=zb-r
print("x-chart D 3.04315: Delta M320 %.15f M384 %.15f diff %.3e"%(za[-1],zb[-1],zb[-1]-za[-1]))
print("  |zb|max %.3g | M384 - resample(M320): max %.3e, 2-norm %.3e (rel %.3e), Delta entry %.3e"%(abs(zb).max(),abs(d[:-1]).max(),np.linalg.norm(d[:-1]),np.linalg.norm(d[:-1])/np.linalg.norm(zb[:-1]),d[-1]))
for name,z,M in (("x-chart 3.04315 M320",za,320),("x-chart 3.04315 M384",zb,384)):
    mx=spec(z,M).max(axis=0); print(" ",name,"max |c_k| (over blocks) at k=",[(int(M*f),"%.1e"%mx[int(M*f)]) for f in (0.5,0.75,0.9,0.99)])
zd,_=ld(P+"I1153-dh610/pilot/p5y_D3.0300_M320.npz")
mx=spec(zd,320).max(axis=0)
print("dh610 3.030 M320: max |c_k| at k=",[(k,"%.1e"%mx[k]) for k in (160,240,288,317)],"|z|max %.3g"%abs(zd).max())
# decay fit exp(-k/k0) over k 200..300 for the three
for name,z,M in (("3.04315 M320",za,320),("3.030 M320",zd,320),("3.04315 M384",zb,384)):
    mx=spec(z,M).max(axis=0); k=np.arange(int(0.5*M),int(0.9*M)); y=np.log(np.maximum(mx[k],1e-300))
    s,i=np.polyfit(k,y,1); print("  decay %s: slope %.4f per k (k0 %.1f); extrapolated |c| at k=M %.1e, at k=1.2M(320->384) %.1e"%(name,s,-1/s,np.exp(i+s*M),np.exp(i+s*1.2*M)))
