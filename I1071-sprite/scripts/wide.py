import json,sys
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); C=json.load(open(W+'classes.json')); S2=json.load(open(W+'signals2.json'))
SM=json.load(open(W+'subjmatch.json')); M=json.load(open(W+'mergetree.json')); BI=json.load(open(W+'branch_issues.json')); I=json.load(open(W+'issues.json'))
f=lambda x:' - ' if x is None else f"{x:.2f}"
for b in sorted(A, key=lambda b:(S2[b]['cd_cov'] if S2[b]['cd_cov'] is not None else -1)):
    s=S2[b]; r=A[b]
    nums=sorted(int(k) for k in BI[b]['nums'])
    st=",".join(f"{k}{I[str(k)]['state'][0] if str(k) in I else '?'}" for k in nums)[:30]
    print(f"{b[7:]:34s} {C[b]['suggest'][:4]} cd={f(s['cd_cov'])} ids={f(s['ids'])} sm={SM[b]['n_match']}/{SM[b]['n']} cf={M[b]['n_conflicts']:2d} ci={M[b]['n_cites']} +{r['n_plus']:3d} {max(c['date'] for c in r['commits'])[5:10]} [{st}]  {r['commits'][0]['subject'][:60]}")
