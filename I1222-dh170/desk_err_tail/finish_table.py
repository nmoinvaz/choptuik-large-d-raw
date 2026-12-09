import json, csv, os
rows = json.load(open(os.path.expanduser('~/scratch1222/desk/desk_rows.json')))
KS10 = 10600.0
def f(x): return float(x) if x not in (None, '') else None
for o in rows:
    ks = o.get('ks') or 0
    o['err_f'] = f(o['err']); o['tail_share'] = (o['err_tail'] / o['err_sum']) if o.get('err_tail') and o.get('err_sum') else None
    if o['cls'] == 'GCR':
        # fresh pc at kfreeze 23 (t_jac ~ 0.60 s/ks on dh170; D 10000's pc 23 exists from #1222, unpushed) + R-At run
        # (70 min at D 10000: 6 products, 2 judges, trueres), both scaled with ks
        t_run = 70 * 60 * ks / KS10
        t_pc = 0.0 if o['D'] == '10000.0' else 0.60 * ks
        o['stop'] = 'recurred rr (GCR, eta 1e-26); no true residual'
        o['pred_min'] = (t_run + t_pc) / 60
        o['pc_note'] = 'pc 23 exists (I1222-dh170, local, not pushed)' if o['D'] == '10000.0' else 'form pc 23 first'
    elif o['cls'] == 'qq-LU':
        o['stop'] = 'direct qd/dd LU (qq Jacobian): no iterative stop, no residual of the step'
        o['pred_min'] = (0.60 + 4 * 0.0179 + 0.0358) * ks / 60
        o['pc_note'] = 'none stored; the LU is formed again'
    else:
        o['stop'] = 'unknown (no release log)'; o['pred_min'] = None
# risk: class GCR first (stale pc gap, products, share), then qq-LU by the share of err_tail in err_sum, then D
def key(o):
    if o['cls'] == 'GCR':
        return (0, -(1 if o['D'] == '10000.0' else 0), -o['pend_share'])
    if o['cls'] == 'qq-LU': return (1, -o['pend_share'], -float(o['D']))
    return (2, 0)
for o in rows:
    o['pend_share'] = (o.get('pend_sum') or 0) / o['err_sum'] if o.get('err_sum') else 0
    if o['D'] == '50000.0': o['pend_share'] = 1.51e-28 / o['err_sum']
rows.sort(key=key)
for i, o in enumerate(rows, 1): o['risk_rank'] = i
cols = ['risk_rank', 'D', 'M', 'ks', 'err', 'err_tail', 'tail_share', 'pend_share', 'pend_sum', 'rem', 'dom_k', 'dom_val', 'dom_kind', 'cls', 'stop', 'tag', 'products', 'res', 'central', 'pc_k', 'state_ok', 'run_states', 'pc_stored', 'pc_in_git', 'pc_note', 'pred_min', 'source']
with open(os.path.expanduser('~/scratch1222/desk/desk_table.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, cols, extrasaction='ignore'); w.writeheader()
    for o in rows: w.writerow({k: (f'{o[k]:.4g}' if isinstance(o.get(k), float) else o.get(k)) for k in cols})
q = [o for o in rows if o['cls'] == 'qq-LU']; g = [o for o in rows if o['cls'] == 'GCR']
print('GCR', len(g), 'qq', len(q), 'unknown', len(rows) - len(g) - len(q))
print('pred total h: GCR', sum(o['pred_min'] for o in g) / 60, 'qq', sum(o['pred_min'] for o in q) / 60)
import collections
bands = collections.OrderedDict([('D<216 (win2/mm5 chains)', lambda D: D < 216), ('216-250', lambda D: 216 <= D < 250), ('250-1000', lambda D: 250 <= D <= 1000), ('1000-8000', lambda D: 1000 < D <= 8000)])
for b, p in bands.items():
    s = [o for o in q if p(float(o['D']))]
    if s: print(b, len(s), 'err_tail share min/med/max', min(o['tail_share'] for o in s), sorted(o['tail_share'] for o in s)[len(s)//2], max(o['tail_share'] for o in s), 'pred h', sum(o['pred_min'] for o in s)/60, 'max min', max(o['pred_min'] for o in s))
print('top qq by share'); 
for o in q[:8]: print(o['D'], o['err'], o['err_tail'], o['tail_share'], o['dom_k'], o['pred_min'])
print('qq with tail share >0.5:', sum(1 for o in q if o['tail_share'] and o['tail_share'] > 0.5))
