"""Markdown table of the continuation pilot: z(D) at 150 bits and the 110-vs-150-bit relative difference."""
import json, glob, sys
rows = {}
for f in sorted(glob.glob('/home/sprite/outac23/cont/profile*.jsonl')):
    for l in open(f):
        r = json.loads(l)
        rows.setdefault(r['profile'], {})[r['D']] = r
for p in sorted(rows):
    print('\nprofile', p)
    print('| D | z (150 bits, 22 digits) | rel. diff 110 vs 150 bits | predictor z |')
    print('|---|---|---|---|')
    for D in sorted(rows[p], key=float):
        r = rows[p][D]
        print('| %s | %s | %s | %s |' % (D, r['z150'][:22], r['rel_diff_110_150'], r['z_pred']))
    worst = max(float(r['rel_diff_110_150']) for r in rows[p].values())
    print('steps %d, largest two-precision difference %.2e' % (len(rows[p]), worst))
