import json,sys
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); C=json.load(open(W+'classes.json'))
for n in sys.argv[1:]:
    b='origin/'+n.replace('wip/feat','feat'); r=A[b]; c=C[b]
    print(f"=== {n} [{c['suggest']}] +{r['n_plus']} last={max(x['date'] for x in r['commits'])[:10]}")
    for p,x in c['files'].items():
        if p.endswith('.md') or p.endswith('.tex') or 'csv' in p.split('.')[-1]:
            v=r['files'][p]
            print(f"   {x['cls']:7s} cov={x['cov']} sh={x['n_sh']} main_has_path={v.get('main_has_path')} {p}")
