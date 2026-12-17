# read-only: the design entry of each kept state; which sub-entries vary
import numpy as np, glob, re, json
rows={}
for p in glob.glob("W*/nh*_M320.npz"):
    if any(s in p for s in ("ckpt","wc_","_r5","fail","first")): continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    rows[n]=json.loads(str(np.load(p,allow_pickle=True)['meta'].item()))["design"]
ns=sorted(rows)
def flat(d,pre=""):
    out={}
    for k,v in d.items():
        if isinstance(v,dict): out.update(flat(v,pre+k+"."))
        else: out[pre+k]=json.dumps(v)
    return out
fl={n:flat(rows[n]) for n in ns}
keys=sorted(set().union(*[set(f) for f in fl.values()]))
for k in keys:
    vals=[fl[n].get(k) for n in ns]
    if len(set(vals))==1: print(f"{k}: same: {vals[0][:100]}")
    else: print(f"{k}: varies: "+" ".join(f"{n}:{v[:24]}" for n,v in zip(ns,vals) if n in (42,50,58,59,62,66,67)))
