"""Run from solver/factored_s with the raw task folder and its sibling I89-weight-sprite present."""
import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import join2_weight as w

out = Path(__file__).resolve().parent
point = out.parent / 'I89-weight-sprite' / 'point.npz'
response = io.BytesIO()
w.run_resp(dict(pointfile=point, out=response))
for k, suffix in [(620, ''), (1000, '_kc1000')]:
    response.seek(0)
    pt = w.Point(point, response, Kc=k)
    try:
        print('s=0.5, nu=0.54, Kc', k, 'admissible', w.grid_row(pt, .5, .54)['admissible'], flush=True)
    except ValueError as e:
        print('rejected', e, flush=True)
    if '--probe' in sys.argv:
        continue
    keys = ('s','nu','nu_eff','tail_sup','kappa','lam','admissible','Z1')
    with open('join2_weight_grid'+suffix+'.csv') as f:
        rows = list(csv.DictReader(f))
    for name in ('stored', 'new'):
        with (out / f'{name}_{k}.csv').open('w', newline='') as f:
            wr = csv.writer(f, lineterminator='\n')
            wr.writerow(keys)
            for original in rows:
                if name == 'stored':
                    wr.writerow([original[key] for key in keys])
                else:
                    r = w.grid_row(pt,float(original['s']),float(original['nu']))
                    wr.writerow(['%.6g' % r[key] for key in keys])
    print(k, len(rows), 'rows', flush=True)
