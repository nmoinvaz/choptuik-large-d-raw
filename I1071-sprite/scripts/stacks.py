import json,sys,collections
A=json.load(open(sys.argv[1]))
P={b:frozenset(c['hash'] for c in r['commits']) for b,r in A.items()}
# union-find on shared plus-commits
par={b:b for b in A}
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
own=collections.defaultdict(list)
for b,s in P.items():
    for h in s: own[h].append(b)
for h,bs in own.items():
    for x in bs[1:]: par[f(x)]=f(bs[0])
cl=collections.defaultdict(list)
for b in A: cl[f(b)].append(b)
out=[]
for k,bs in cl.items():
    if len(bs)==1: continue
    bs.sort(key=lambda b:-len(P[b]))
    top=bs[0]
    print(f"CLUSTER top={top} (+{len(P[top])})")
    for b in bs[1:]:
        sub = P[b] <= P[top]
        print(f"    {b} +{len(P[b])} subset_of_top={sub} shared_with_top={len(P[b]&P[top])}")
print("singletons:", sum(1 for k,bs in cl.items() if len(bs)==1))
json.dump({b:sorted(s) for b,s in P.items()}, open(sys.argv[2],'w'))
