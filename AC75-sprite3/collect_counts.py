"""Builds radial_counts.csv from the radial_count_*.json files."""
import json, glob, csv, os
O = os.path.expanduser('~/outac75')
rows = []
for f in sorted(glob.glob(O + '/radial_count_*.json')):
    txt = open(f).read().strip()
    if not txt:
        rows.append([os.path.basename(f), '', '', '', '', '', '', '', '', '', 'empty or failed']); continue
    r = json.loads(txt)
    rows.append([os.path.basename(f), r.get('n', 3), '[%s,%s]x[-%s,%s]' % (r['re0'], r['re1'], r['im'], r['im']), r['h'], 'K=%s xi_m=%s xi_c=%s delta=%s frac=%s prec=%s' % (r['K'], r['xi_m'], r['xi_c'], r['delta'], r['frac'], r['prec']),
                 r['count'], r['winding'], r['winding_fine'], r['max_phase_step'], r['evals'], 'ok' if r['ok'] else 'NOT OK'])
with open(O + '/radial_counts.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['file', 'n', 'box (Re lam) x (Im lam)', 'h', 'resolution', 'count', 'winding at h', 'winding at 0.7h', 'max phase step (rad)', 'evaluations', 'status'])
    w.writerows(rows)
print(open(O + '/radial_counts.csv').read())
