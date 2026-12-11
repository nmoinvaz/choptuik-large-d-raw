"""Relabel step-3 nodes (M = 64, index j) as M = 128 nodes (index 2j) and write seed records for the odd neighbours.
usage: relabel.py tag c r files... ; writes ~/outac22c/cc/<tag>_M128_even.jsonl and seeds <tag>_seed_j<J>.jsonl"""
import sys, json, os
tag, c, r = sys.argv[1:4]
files = sys.argv[4:]
recs = {}
for fn in files:
    for l in open(fn):
        d = json.loads(l)
        if d['c'] == c and d['r'] == r and d['M'] == 64:
            recs[d['j']] = d
out = os.path.expanduser('~/outac22c/cc/')
with open(out + tag + '_M128_even.jsonl', 'w') as fh:
    for j in sorted(recs):
        d = dict(recs[j]); d['j'] = 2*j; d['M'] = 128; d['relabeled_from'] = 'step3 M=64 j=%d' % j
        fh.write(json.dumps(d) + '\n')
# seeds: for odd J, the record of the even neighbour J-1 (J = 63 -> 64), labelled J
for J in range(1, 64, 2):
    nb = (J - 1)//2 if J < 63 else 32   # neighbour below (M=64 index), except the last one uses 64
    d = dict(recs[nb]); d['j'] = J; d['M'] = 128
    with open(out + '%s_seed_j%d.jsonl' % (tag, J), 'w') as fh:
        fh.write(json.dumps(d) + '\n')
print(len(recs), 'nodes')
