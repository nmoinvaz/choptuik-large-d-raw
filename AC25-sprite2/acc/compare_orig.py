"""regression: the modified script against the unmodified one (git show of main 20152ec2) at d = 3, same DPS and N"""
import json, sys
def recs(f):
    out = {}
    for l in open(f):
        if l.startswith('{'):
            r = json.loads(l); out[r['label']] = r
    return out
ok = True
for tag, mine, orig in (('60/170', 'out_wavemap_60_170.txt', '../orig/out_orig_60_170.txt'), ('80/240', 'out_wavemap_80_240.txt', '../orig/out_orig_80_240.txt')):
    m = recs('/home/sprite/outac25/acc/' + mine); o = recs('/home/sprite/outac25/acc/' + orig)
    same = {('f1', k): m['f1'][k] == o['f1'][k] for k in ('a', 'b', 'lambda1')}
    same.update({('f0', k): m['f0'][k] == o['f0'][k] for k in ('a', 'b')})
    print(tag, 'strings identical:', all(same.values()), '(lambda1 %s...)' % m['f1']['lambda1'][:30])
    ok &= all(same.values())
sys.exit(0 if ok else 1)
