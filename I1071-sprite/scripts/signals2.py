import json,sys,collections
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); ID=json.load(open(W+'idcheck.json'))
REC=('.json','.jsonl','.log','.csv','.txt','.npz','.npy','.svg','.pdf','.png','.out','.tsv')
def sig(b):
    r=A[b]; cd_n=cd_in=0; rec_n=rec_in=0; rec_abs=0; rec_regen=0; cd_bad=[]; rec_bad=[]
    for p,v in r['files'].items():
        k=v['kind']
        if k!='text': continue
        n=v.get('n_sh',0); ins=v.get('n_sh_either',0)
        isrec = p.endswith(REC)
        if isrec:
            rec_n+=n; rec_in+=ins
            if n and ins/n<0.9:
                (rec_regen if v['main_has_path'] else (rec_abs:=rec_abs+1)) if False else None
                if v['main_has_path']: rec_regen+=1
                else: rec_abs+=1
                rec_bad.append(p)
        else:
            cd_n+=n; cd_in+=ins
            if n>=5 and ins/n<0.9: cd_bad.append((p,round(ins/n,2),n))
    i=ID[b]
    return dict(cd_cov=(cd_in/cd_n if cd_n else None),cd_n=cd_n,rec_cov=(rec_in/rec_n if rec_n else None),rec_n=rec_n,
                rec_regen=rec_regen,rec_abs=rec_abs,ids=(i['n_in_main']/i['n_ids'] if i['n_ids'] else None),n_ids=i['n_ids'],cd_bad=cd_bad,rec_bad=rec_bad,
                bins=sum(1 for v in r['files'].values() if v['kind']=='binary_differs'),
                gone=sum(1 for v in r['files'].values() if v['kind']=='absent_at_tip'))
if __name__=='__main__':
    S={b:sig(b) for b in A}
    json.dump(S,open(W+'signals2.json','w'),indent=1)
    C=json.load(open(W+'classes.json'))
    f=lambda x:'  - ' if x is None else f"{x:.2f}"
    print("branch                              sug  cd_cov cd_n | rec_cov rec_n regen abs | ids n_ids bins")
    for b,s in sorted(S.items(), key=lambda kv:(kv[1]['cd_cov'] if kv[1]['cd_cov'] is not None else 2)):
        print(f"{b[7:]:36s} {C[b]['suggest'][:4]} {f(s['cd_cov'])} {s['cd_n']:6d} | {f(s['rec_cov'])} {s['rec_n']:6d} {s['rec_regen']:3d} {s['rec_abs']:3d} | {f(s['ids'])} {s['n_ids']:4d} {s['bins']:2d}")
