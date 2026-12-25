"""carry.py OUT NAME=C NAME1=FILE1=C1 [NAME2=FILE2=C2 ...]: a start at M 192 for padded/NAME_lift192.rts, the padded M 128
state with the signed constraint C: that state plus d = C (d_k / C_k carried on in mu by the polynomial through the
points), d_k = solved/FILEk.rts - padded/NAMEk_lift192.rts; mu and D stay. d follows C: their cosines are 0.993 and more"""
import struct,sys
def load(p):
    L=open(p).read().split("\n"); i=next(k for k,l in enumerate(L) if l.startswith("n "))+1; n=int(L[i-1].split()[1])
    return L,i,[struct.unpack(">d",bytes.fromhex(l.split()[0]))[0] for l in L[i:i+n]]
out=sys.argv[1]; n,C=sys.argv[2].split("="); C=float(C); L,i,z=load(f"padded/{n}_lift192.rts"); P=[]
for a in sys.argv[3:]:
    p,s,c=a.split("="); (Lp,_,zp),(Ls,_,zs)=load(f"padded/{p}_lift192.rts"),load(f"solved/{s}.rts"); assert Lp[2:4]==Ls[2:4]==L[2:4],(p,s)
    P.append((zp[-1],[(y-x)/float(c) for x,y in zip(zp,zs)]))
w=[]
for j,(a,_) in enumerate(P):
    t=1.0
    for k,(b,_) in enumerate(P):
        if k!=j: t*=(z[-1]-b)/(a-b)
    w.append(t)
d=[C*sum(t*p[1][k] for t,p in zip(w,P)) for k in range(len(z))]
print("weights",*[f"{t:.3f}" for t in w],"|d|",sum(x*x for x in d[:-1])**.5)
for k in range(len(z)-1): L[i+k]=struct.pack(">d",z[k]+d[k]).hex()+" "+struct.pack(">d",0.0).hex()
open(out,"w").write("\n".join(L))
