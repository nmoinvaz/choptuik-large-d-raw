# patch_series.py: write the series rows of delta_all.csv from delta_series.csv (what export_delta_all.series_rows and the table writer do), from hp/
import csv, io, sys
sys.argv = ['export_delta_all.py']
sys.path.insert(0, '.')
import export_delta_all as E
ser = {r['D']: r for r in csv.DictReader(open('data/delta_series.csv', encoding='utf-8')) if r['use'] == 'row'}
p = 'data/delta_all.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.reader(io.StringIO(raw)))
h = rows[0]
ix = {c: h.index(c) for c in h}
n = changed = 0
for r in rows[1:]:
    if r[ix['kind']] != 'series':
        continue
    s = ser[r[ix['D']]]
    n += 1
    d = dict(zip(h, r))
    d.update(Delta_q0=s['Delta_q0'], Delta_q1=s['Delta_q1'], Delta_q2='', Delta_q3='')
    new = dict(d, Delta=E.delta_str(d), err=s['E'], err_kind=s['err_kind'])
    new_row = [new[c] for c in h]
    if new_row != r:
        r[:] = new_row
        changed += 1
out = io.StringIO()
csv.writer(out, lineterminator=nl).writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(n, 'series rows,', changed, 'changed;', len(ser), 'in delta_series.csv')
