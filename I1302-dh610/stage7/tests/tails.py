"""the horizon and centre series' last terms at the layout's end nodes, per stored state: prints name D M last/largest for both"""
import sys, os, glob, csv
H=os.path.expanduser("~/Source/t5-1302s6/hp"); sys.path[:0]=[H,H+"/i1153"]
import numpy as np
from hpkernel.driver import load
import pilot
from multiprocessing import Pool
R=os.path.expanduser("~/Source/raw-1302/I1302-dh610/")
def one(p):
    zh,zl,m=load(p); zh,zl=np.array(zh),np.array(zl); M=int(m["M"]); n=list(m["nodes"]); out=[]
    try: ch=pilot.Chart(zh,zl,m,1,0.0,0.0,0,1e-30,0.05,[list(g) for g in m["segs"]],None,lambda s:None)
    except BaseException as e: return f"{os.path.relpath(p,R)} {type(e).__name__} {e}"
    for w,u in ((1,1-n[-1]),(0,n[0])):
        h,l=ch.s.series(zh,zl,w,True); c=(h+l).reshape(-1,4,M); t=u/ch.s.series_scale(w)
        s=np.abs(c).max(axis=(1,2))*t**np.arange(c.shape[0]); out+=[s[-3:].max(),s.max(),c.shape[0]]
    return "%-52s D %.8f M %d horizon %.2e / %.2e (%d terms) centre %.2e / %.2e (%d)"%(os.path.relpath(p,R),m["D"],M,*out)
if __name__=="__main__":
    ps=[]
    for st in ("stage3/walk","stage4/walk","stage5/walk","stage6/walk"):
        q=[p for p in glob.glob(R+st+"/w*_M*.npz") if not p.endswith(("_ckpt.npz","_fail.npz"))]
        q.sort(key=lambda p:-load(p)[2]["D"]); ps+=q if st=="stage6/walk" else q[::6]+q[-1:]
    ps+=glob.glob(R+"stage5/mcheck150/m*s5_*_M*.npz"); ps=[p for p in ps if "ckpt" not in p]
    with Pool(6) as pool:
        for r in pool.imap(one,ps): print(r,flush=True)
