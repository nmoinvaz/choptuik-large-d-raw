import json, sys, collections
from math import comb
def mult(d,l):
    if l<2: return 1 if l==0 else d
    return comb(d+l-1,l)-comb(d+l-3,l-2)
rows=[json.loads(l) for l in open('/home/sprite/outac76/raw/sweep_d5_12.jsonl')]
rows+= [dict(d=7,ell=r['ell'],contour=r['contour'],count=r['count'],ok=r['ok']) for r in []]
by=collections.defaultdict(dict)
for r in rows: by[(int(r['d']),r['ell'])][r['contour']]=r
print('| d | l=0 | l=1 | l=2 | l=3 | l=4 | l=5 | total with multiplicity | phase ok |')
print('|---|---|---|---|---|---|---|---|---|')
for d in (5,6,8,9,10,11,12):
    cells=[];tot=[0,0];ok=True;missing=False
    for l in range(6):
        c=by.get((d,l),{})
        if 0 in c and 1 in c:
            cells.append('%d / %d'%(c[0]['count'],c[1]['count'])); 
            for i in (0,1): tot[i]+=mult(d,l)*c[i]['count']
            ok&=c[0]['ok'] and c[1]['ok']
        else:
            cells.append('(%s)'%','.join(str(c[k]['count']) for k in sorted(c)) if c else 'pending'); missing=True
    print('| %d | %s | %s%s | %s |'%(d,' | '.join(cells),'%d / %d'%tuple(tot),'' if not missing else ' (incomplete)',ok))
