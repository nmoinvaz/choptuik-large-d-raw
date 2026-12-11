import json, glob, os, csv
rows = []
for f in sorted(glob.glob(os.path.expanduser('~/outac75b/counts/*.json'))):
    n = os.path.basename(f)[:-5]
    try:
        d = json.load(open(f))
    except Exception:
        continue
    ex = open(f[:-5] + '.exit').read().strip() if os.path.exists(f[:-5] + '.exit') else ''
    rows.append(dict(name=n, ell=d['ell'], box='[%s,%s]x[-%s,%s]' % (d['re0'], d['re1'], d['im'], d['im']), K=d['K'], xi_m=d['xi_m'],
                     count=d['count'], winding=round(d['winding'], 9), winding_fine=round(d['winding_fine'], 9),
                     max_phase_step=round(d['max_phase_step'], 4), evals=d['evals'], seconds=d['seconds'], ok=d['ok'], exit=ex))
w = csv.DictWriter(open(os.path.expanduser('~/outac75b/nonradial_counts.csv'), 'w', newline=''), fieldnames=list(rows[0].keys()))
w.writeheader(); w.writerows(rows)
for r in rows: print(r)
