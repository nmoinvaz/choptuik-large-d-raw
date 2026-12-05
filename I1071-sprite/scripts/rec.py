import json,sys
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); C=json.load(open(W+'classes.json'))
BI=json.load(open(W+'branch_issues.json')); I=json.load(open(W+'issues.json'))
Q=json.load(open(W+'quoted.json')); ID=json.load(open(W+'idcheck.json')); M=json.load(open(W+'mergetree.json'))
nsubj=int(sys.argv[1]); nf=int(sys.argv[2])
for n in sys.argv[3:]:
    b='origin/'+n; r=A[b]; c=C[b]
    nums={int(k):v for k,v in BI[b]['nums'].items()}
    st=",".join(f"#{k}{I[str(k)]['state'][0] if str(k) in I else '?'}" for k in sorted(nums))
    q=Q[b]; m=M[b]
    print(f"=== {n} [{c['suggest']} lack={c['lacking_share']}] +{r['n_plus']}/ahead{r['ahead']} last={max(x['date'] for x in r['commits'])[:10]} issues[{st}] conflicts={m['n_conflicts']} numbers={q['n_in_main']}/{q['n_tokens']} cited={m['n_cites']} ids={ID[b]['n_in_main']}/{ID[b]['n_ids']}")
    for x in r['commits'][:nsubj]: print(f"    . {x['hash'][:8]} {x['subject'][:150]}")
    if len(r['commits'])>nsubj: print(f"    . ... {len(r['commits'])-nsubj} more; last: {r['commits'][-1]['subject'][:110]}")
    for i,pth in ID[b]['missing_ex'][:int(nf)]: print(f"      id-missing: {i[:90]}  ({pth})")
    fs=sorted(c['files'].items(), key=lambda kv:-(kv[1]['n_sh'] or 0))[:nf]
    for p,x in fs: print(f"      {x['cls']:7s} cov={x['cov']} sh={x['n_sh']} {p}")
