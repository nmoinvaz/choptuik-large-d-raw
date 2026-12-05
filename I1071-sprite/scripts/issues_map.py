import json,glob,re,collections,sys
A=json.load(open(sys.argv[1]))
I={}
for f in sorted(glob.glob('/home/sprite/out1071/api/issues_p*.json')):
    for x in json.load(open(f)):
        I[x['number']]=dict(state=x['state'],pr='pull_request' in x,title=x['title'],closed=x.get('closed_at'),updated=x['updated_at'])
json.dump({str(k):v for k,v in I.items()},open('/home/sprite/out1071/work/issues.json','w'),indent=0)
allnums=collections.Counter()
out={}
for b,r in A.items():
    nums=collections.Counter()
    for c in r['commits']:
        for n in c['issues']: nums[n]+=1
    bn=re.search(r'/(?:i|sa-|xf-|m)(\d{3,4})\b',b)
    out[b]=dict(nums=dict(nums),branchnum=int(bn.group(1)) if bn else None)
    allnums.update(nums.keys())
unk=[n for n in allnums if n not in I]
print("distinct numbers named:",len(allnums),"unknown to API list:",sorted(unk))
print("open:",sorted(n for n in allnums if n in I and I[n]['state']=='open'))
print("PRs:",sorted(n for n in allnums if n in I and I[n]['pr']))
json.dump(out,open('/home/sprite/out1071/work/branch_issues.json','w'))
