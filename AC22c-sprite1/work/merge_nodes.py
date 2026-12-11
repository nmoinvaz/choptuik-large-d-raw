import json, glob, os
O = os.path.expanduser('~/outac22c/cc/')
best = {}
files = sorted(glob.glob(O + 'f_*.jsonl')) + [O + 'pilot256_j64.jsonl']
for fn in files:
    for l in open(fn):
        d = json.loads(l)
        if d['prec'] != 256 or d['M'] != 128:
            continue
        j = d['j']
        if j not in best or float(d['planted_rel']) < float(best[j]['planted_rel']):
            best[j] = d
miss = sorted(set(range(65)) - set(best))
print(len(best), 'nodes at 256 bits; missing', miss)
print('max planted_rel', max(float(d['planted_rel']) for d in best.values()))
if not miss:
    with open(O + 'c050_r040_M128_final.jsonl', 'w') as fh:
        for j in range(65):
            fh.write(json.dumps(best[j]) + '\n')
    print('written c050_r040_M128_final.jsonl')
