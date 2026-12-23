import sys, glob, json
H="/home/nathan/Source/t5-1302s6/hp"; sys.path[:0]=[H,H+"/i1153",H+"/i1302"]
import numpy as np
from hpkernel.driver import load
from pilot import Chart, start_state
R="/home/nathan/Source/raw-1302/I1302-dh610/stage6/walk/"
L=lambda k,suf="": load(glob.glob(R+f"w{k}s6_*_M384{suf}.npz")[0])
D0=lambda k: next(l for l in open(glob.glob(R+f"w{k}s6_*M384.jsonl")[0]))
import csv
y={int(r["W"]):r["Delta"] for r in csv.DictReader(open(R+"points.csv"))}
from decimal import Decimal, getcontext; getcontext().prec=50
def d0(k): return str(3*Decimal(y[k-2])-3*Decimal(y[k-4])+Decimal(y[k-6]))
cases=[("W160 solved",lambda: start_state(*L(160))),
 ("W162 now",lambda: start_state(*L(162,"_ckpt"))),
 ("W162 secant",lambda: start_state(*L(160),3+187/32000,d0(162),L(158))),
 ("W162 parabola",lambda: start_state(*L(160),3+187/32000,d0(162),L(158),L(156))),
 ("W160 parabola",lambda: start_state(*L(158),3+189/32000,d0(160),L(156),L(154))),
 ("W158 parabola",lambda: start_state(*L(156),3+191/32000,d0(158),L(154),L(152)))]
for nm,f in cases:
    zh,zl,meta,segs,iv=f(); M=int(meta["M"])
    ch=Chart(zh,zl,meta,5,1.45e-3,5.5,0,1e-30,0.05,segs,iv,lambda m:None)
    fh,fl=ch.s.residual(zh,zl); F=np.asarray(fh)+np.asarray(fl); n=(F.size-1)//M
    b=np.array([abs(F[i*M:(i+1)*M]).max() for i in range(n)]); o=np.argsort(-b)[:6]
    print(nm,"D",meta["D"],"max|F| %.3e"%abs(F).max(),"K",len(ch.nodes),"rows",n, "kc,ks,kt",ch.kc,ch.ks,ch.kt)
    print("   by 4-field block:"," ".join("%d:%.0e"%(i,b[4*i:4*i+4].max()) for i in range((n+3)//4)))
    for i in o[:4]:
        v=F[i*M:(i+1)*M]; j=int(abs(v).argmax()); print("   row block %d (block %d field %d) j %d:"%(i,i//4,i%4,j)," ".join("%.1e"%x for x in v[max(0,j-4):j+5]))
    sys.stdout.flush()
