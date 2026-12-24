import re,sys
def clean(f):
    out=[]
    for l in open(f):
        l=l.rstrip("\n")
        l=re.sub(r"^\[ *\d+ s\] ","",l)
        l=re.sub(r"code nk_point.py \w+, ","code nk_point.py HASH, ",l)
        out.append(l)
    return out
for n in sys.argv[1:]:
    a,b=clean(f"{n}_old.log"),clean(f"{n}_new.log")
    print("==",n,"identical" if a==b else "DIFFERENT")
    if a!=b:
        for i,(x,y) in enumerate(zip(a,b)):
            if x!=y: print("  old:",x[:400]); print("  new:",y[:400])
        if len(a)!=len(b): print("  line counts",len(a),len(b))
