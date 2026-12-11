import json, sys
rows = [json.loads(l) for l in open('/home/sprite/outac23b/wind/wind_runs.jsonl')]
print('| table | D | rectangle Re x Im | h0 | tag | winding | count | evals | finest step | real zeros found (trend fit) |')
print('|---|---|---|---|---|---|---|---|---|---|')
order = lambda r: (r['table'].replace('_xm', '_'), r['rect'][1], r['rect'][3], r['tag'])
for r in sorted(rows, key=order):
    a, b, c, d = r['rect']
    print('| %s | %s | (%g, %g) x (%g, %g) | %g | %s | %.9f | %d | %d | %.3g | %s |' % (
        r['table'][:-5], r['D'], a, b, c, d, r['h0'], r['tag'], r['winding'], r['count'], r['evaluations'], r['finest_step'],
        ', '.join('%.6g' % z for z in r['real_zeros'])))
