import json,sys
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); C=json.load(open(W+'classes.json'))
k=int(sys.argv[1])
for n in sys.argv[2:]:
    b='origin/'+n; c=C[b]; r=A[b]
    print("=====",n,c['suggest'],c['lacking_share'])
    for p,x in c['files'].items():
        if x['cls'] in ('PART','MISSING'):
            v=r['files'][p]
            if v['kind']!='text':
                print("  ",x['cls'],p,v['kind']); continue
            print(f"  {x['cls']} cov={x['cov']} added={v['n_added']} lines-missing={v['n_missing']} {p}")
            for s in v['missing_sample'][:k]: print("      -",s[:170])
