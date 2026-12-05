import json,sys
A=json.load(open(sys.argv[1])); names=sys.argv[2:]
for b in names:
    r=A['origin/'+b] if 'origin/'+b in A else A[b]
    print("=====",b,"plus",r['n_plus'],"ahead",r['ahead'])
    for p,v in r['files'].items():
        if v['kind']!='text': 
            if v['kind'] not in ('identical',): print("  ",p,v['kind'],v.get('main_has_path'))
            continue
        print(f"  {p}: added={v['n_added']} same={v['n_same_path']} elsewhere={v['n_elsewhere']} missing={v['n_missing']} main_has_path={v['main_has_path']} -> {v['elsewhere_files'][:2]}")
        for s in v['missing_sample'][:4]: print("      -",s[:150])
