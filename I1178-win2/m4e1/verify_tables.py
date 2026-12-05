# verify_tables.py: the parts of export_delta_all.py --verify that need no raw folders: the series fingerprint, the series rows, the weak pivot's coverage
import csv, sys
sys.argv = ['export_delta_all.py']
sys.path.insert(0, '.')
import export_delta_all as E
rows = list(csv.DictReader(open('data/delta_all.csv', encoding='utf-8')))
sc = list(csv.DictReader(open('data/delta_series.csv', encoding='utf-8')))
bad = 0
fp = E.series_input(rows)
print('fingerprint: delta_series.csv', sc[0]['input'], 'table', fp, 'OK' if fp == sc[0]['input'] else 'DIFFERS')
bad += fp != sc[0]['input']
ser = {r['D']: r for r in sc if r['use'] == 'row'}
tab = {r['D']: r for r in rows if r['kind'] == 'series'}
for d, r in tab.items():
    s = ser[d]
    if (r['err'], r['err_kind'], r['Delta_q0'], r['Delta_q1']) != (s['E'], s['err_kind'], s['Delta_q0'], s['Delta_q1']) or r['Delta'] != E.delta_str(r):
        bad += 1
        print('DIFFERS: series row', d)
print(len(tab), 'series rows equal their delta_series.csv rows;', len(ser) - len(tab), 'of the 16 left out where a direct solve holds the D')
cov = {r['D']: E.total([r['Delta_q0'], r['Delta_q1']]) for r in sc if r['use'] == 'chain'}
past = [r for r in rows if r['kind'] == 'chain_fit' and float(r['D']) > E.WP_FROM + E.TOL_D]
worst, ncov = (0.0, None), 0
for r in past:
    if r['D'] not in cov:
        continue
    d = abs(float(E.total([r[f'Delta_q{i}'] for i in range(4)]) - cov[r['D']]))
    q = d / float(r['err']) if r['err'] else float('inf')
    worst = max(worst, (q, r['D']))
    if q > 1:
        bad += 1
        print('DIFFERS: weak pivot row', r['D'], q)
    else:
        ncov += 1
print(f'weak pivot: {ncov} of {len(past)} chain_fit rows past {E.WP_FROM} within their err of the series; largest |chain - series|/err {worst[0]:.3f} at D {worst[1]}')
print('problems:', bad)
sys.exit(1 if bad else 0)
