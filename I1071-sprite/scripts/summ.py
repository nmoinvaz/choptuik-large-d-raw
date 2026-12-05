import json,sys,collections
A=json.load(open(sys.argv[1]))
rows=[]
for b,r in A.items():
    F=r['files']; kinds=collections.Counter(v['kind'] for v in F.values())
    na=sum(v.get('n_added',0) for v in F.values()); ns=sum(v.get('n_same_path',0) for v in F.values())
    ne=sum(v.get('n_elsewhere',0) for v in F.values()); nm=sum(v.get('n_missing',0) for v in F.values())
    nonid=[p for p,v in F.items() if v['kind'] in ('text','binary_differs')]
    rows.append((b,r['n_plus'],r['ahead'],len(F),kinds.get('identical',0),kinds.get('absent_at_tip',0),kinds.get('no_added_lines',0),kinds.get('binary_differs',0),na,ns,ne,nm))
print("branch plus ahead nfiles ident absent noadd bin | added same elsew missing | miss%")
for x in sorted(rows,key=lambda x:(x[11]/(x[8] or 1))):
    pct = 100*x[11]/x[8] if x[8] else 0
    print(f"{x[0][7:]:42s} {x[1]:3d} {x[2]:3d} {x[3]:3d} {x[4]:3d} {x[5]:3d} {x[6]:3d} {x[7]:2d} | {x[8]:6d} {x[9]:6d} {x[10]:6d} {x[11]:6d} | {pct:5.1f}")
