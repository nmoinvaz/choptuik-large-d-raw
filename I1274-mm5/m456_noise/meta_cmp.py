# read-only: which meta entries differ between the kept walk states W41..W66
import numpy as np, glob, re, json, hashlib
rows={}
for p in glob.glob("W*/nh*_M320.npz"):
    if any(s in p for s in ("ckpt","wc_","_r5","fail","first")): continue
    m=re.match(r"W(\d+)/",p)
    if not m: continue
    n=int(m.group(1))+1
    if n<42: continue
    meta=json.loads(str(np.load(p,allow_pickle=True)['meta'].item())); rows[n]=meta
ns=sorted(rows); keys=sorted(set().union(*[set(r) for r in rows.values()]))
for k in keys:
    vals=[json.dumps(rows[n].get(k),sort_keys=True) for n in ns]
    u=len(set(vals))
    if u==1: print(f"{k:12s} same in all {len(ns)}: {vals[0][:90]}")
    else:
        print(f"{k:12s} {u} distinct values; first {vals[0][:60]!r} last {vals[-1][:60]!r}")
for k in ("h","hp","segs"):
    hs=[hashlib.sha256(json.dumps(rows[n].get(k)).encode()).hexdigest()[:8] for n in ns]
    print(k,"hash by point:", " ".join(f"{n}:{h}" for n,h in zip(ns,hs) if n in (42,50,58,59,60,61,62,66,67)))
