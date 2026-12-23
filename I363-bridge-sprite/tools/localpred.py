import sys; sys.path.insert(0,"/home/sprite/w363u/solver/inner_stokes")
import complex_amp_bridge as B, numpy as np
B.PATH=(-1.41704,-1.31709,0.2,0.22041)
R="/home/sprite/raw363u/I363-bridge-sprite/in/"
n12=B.read_nodes([R+"sector_R12_K16_12.jsonl"]); n13=B.read_nodes([R+"sector_R12_K16_13.jsonl"])
# hide the last w of each front; predict the hidden records from k own-side nodes at spacing s (Hermite), both fronts
for name,nodes,sgn,edge in (("12",n12,-1,-1.41704),("13",n13,+1,-1.31709)):
  for w in (0.005,0.01,0.02):
    hid=[c for c in nodes if sgn*(c["t"].real-edge)<w-1e-12] if sgn==-1 else [c for c in nodes if c["t"].real<edge+w]
    if sgn==-1: hid=[c for c in nodes if c["t"].real>edge-w]; keep=[c for c in nodes if c["t"].real<=edge-w]
    else: keep=[c for c in nodes if c["t"].real>=edge+w]
    e0=keep[-1]["t"].real if sgn==-1 else keep[0]["t"].real
    for k,s in ((2,0.002),(3,0.002),(3,0.005),(4,0.005),(4,0.01),(5,0.01)):
        offs=[i*s for i in range(k)]
        try:
            ns=B.pick_side(keep,e0,sgn,offs)
        except Exception as e: continue
        ns=sorted(ns,key=lambda c:c["t"].real)
        errs=[]
        for h in hid[::max(1,len(hid)//4)]:
            v=B.Interp(ns,"herm")(np.array([h["t"]]))[0]; errs.append((abs(h["t"].real-e0),float(np.max(np.abs(v-h["u"])/np.abs(h["u"])))))
        print(f"front {name} hide {w}: Hermite k={k} spacing {s}: "+" ".join(f"d{d:.4f}:{e:.0e}" for d,e in errs),flush=True)
