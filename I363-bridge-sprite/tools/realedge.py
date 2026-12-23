import sys; sys.path.insert(0,"/home/sprite/w363u/solver/inner_stokes")
import complex_amp_bridge as B, numpy as np
B.PATH=(-1.41704,-1.31709,0.2,0.22041)
R="/home/sprite/raw363u/I363-bridge-sprite/in/"
n12=B.read_nodes([R+"sector_R12_K16_12.jsonl"]); n13=B.read_nodes([R+"sector_R12_K16_13.jsonl"])
for side in ("12","13"):
  for w in (0.005,0.01,0.02,0.03):
    for kind,offs in (("aaa","g10"),("herm","h4"),("aaa","g6")):
        if side=="12":
            hid=[c for c in n12 if c["t"].real>-1.41704-w]; keep=[c for c in n12 if c["t"].real<=-1.41704-w]+n13
        else:
            hid=[c for c in n13 if c["t"].real<-1.31709+w]; keep=n12+[c for c in n13 if c["t"].real>=-1.31709+w]
        keep=sorted(keep,key=lambda c:c["t"].real)
        errs=[]
        for h in hid[::max(1,len(hid)//6)]:
            arg=h["t"].real
            try:
                ns,_=B.side_nodes(keep,arg,B.OFFS[offs]); v=B.Interp(ns,kind)(np.array([h["t"]]))[0]
                errs.append((abs(arg-(-1.41704 if side=="12" else -1.31709)), float(np.max(np.abs(v-h["u"])/np.abs(h["u"])))))
            except Exception as e: errs.append((0,float("nan")))
        print(f"hide {w} rad at the {side} front, {kind} {offs}: "+" ".join(f"d{d:.3f}:{e:.0e}" for d,e in errs),flush=True)
