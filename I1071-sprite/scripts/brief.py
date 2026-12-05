import json,sys
A=json.load(open('/home/sprite/out1071/work/analysis.json'))
BI=json.load(open('/home/sprite/out1071/work/branch_issues.json'))
I=json.load(open('/home/sprite/out1071/work/issues.json'))
maxsub=int(sys.argv[1]); 
for n in sys.argv[2:]:
    b='origin/'+n
    r=A[b]
    nums={int(k):v for k,v in BI[b]['nums'].items()}
    st=",".join(f"#{k}:{I[str(k)]['state'][0] if str(k) in I else '?'}" for k in sorted(nums))
    print(f"=== {n}  plus={r['n_plus']} ahead={r['ahead']} behind={r['mb_behind']} last={max(c['date'] for c in r['commits'])[:10]} issues[{st}]")
    for c in r['commits'][:maxsub]:
        print(f"   {c['hash'][:8]} {c['date'][:10]} {c['subject'][:130]}")
    if len(r['commits'])>maxsub: print(f"   ... +{len(r['commits'])-maxsub} more")
    print("   files:", ", ".join(f"{p}[{v['kind'][0]}]" for p,v in list(r['files'].items())[:14]), ("..." if len(r['files'])>14 else ""))
