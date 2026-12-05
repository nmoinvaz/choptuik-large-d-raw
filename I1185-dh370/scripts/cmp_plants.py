#!/usr/bin/env python3
"""cmp_plants.py A.jsonl B.jsonl [K]: compare plant records by name, excluding 'seconds'. Prints per name the largest relative difference of any float leaf (a None or nan on one side is counted as a flip)
(est, info, truth) and how many leaves differ; and the overall maximum. Records in only one file are listed."""
import json, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cmpkeys import leaves
def load(p):
    d = {}
    for l in open(p):
        if l.strip():
            r = json.loads(l); d[r['name']] = r
    return d
A, B = load(sys.argv[1]), load(sys.argv[2])
print('only in A:', sorted(set(A) - set(B)))
print('only in B:', sorted(set(B) - set(A)))
rows = []
for n in A:
    if n not in B: continue
    a = {k: v for k, v in A[n].items() if k != 'seconds'}; b = {k: v for k, v in B[n].items() if k != 'seconds'}
    if a == b:
        rows.append((n, 0, 0, 0.0, '', 0)); continue
    la, lb = dict(leaves(a)), dict(leaves(b))
    nd, mx, wh, nf = 0, 0.0, '', 0
    for k in set(la) | set(lb):
        x, y = la.get(k), lb.get(k)
        if x == y: continue
        nd += 1
        if isinstance(x, float) and isinstance(y, float) and (x != x or y != y):
            nf += 1
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)):
            r = abs(x - y) / max(abs(x), abs(y), 1e-300)
            if r > mx: mx, wh = r, k
        else:
            nf += 1
    rows.append((n, len(la), nd, mx, wh, nf))
rows.sort(key=lambda r: -r[3])
print(f'{len(rows)} common records, {sum(1 for r in rows if r[2] == 0)} identical')
for r in rows[:12]:
    print(f'  {r[0]:34s} leaves {r[1]:5d} differ {r[2]:5d} (None or nan flips {r[5]:3d}) max rel of the rest {r[3]:.3e} at {r[4][:50]}')
print('overall max rel of numeric leaves (None/nan flips excluded):', max(r[3] for r in rows), ';', sum(r[5] for r in rows), 'flips in', sum(1 for r in rows if r[5]), 'records')
