"""Write ~/outac30/sonic_scan_solutions.csv: every solution (ZERO / TANGENT / resonant ZERO) the scans found, from the raw jsonl."""
import json, glob, os, csv
R = os.path.expanduser('~/outac30/raw')
H = os.path.expanduser('~/outac30')


def load(pat):
    out = []
    for fn in sorted(glob.glob(R + '/' + pat)):
        for l in open(fn):
            r = json.loads(l)
            r['_f'] = os.path.relpath(fn, R)
            out.append(r)
    return out


rows, seen = [], set()
def add(gamma, pS, root, cls, ys, pm, R0, ratio, how, f):
    key = (gamma, pS, root, cls, ys[:18])
    if key in seen:
        return
    seen.add(key)
    kind = '' if ratio is None else ('node' if ratio > 0 else 'saddle')
    rows.append(dict(gamma=gamma, pS=pS, root=root, cls=cls, y_s=ys, y_s_pm=pm, R0=R0, ratio_D1_other_over_this=ratio, sonic_point=kind, found_by=how, file=f))


for pat, g, ps in (('s1e/roots_?.jsonl', '1', '1'), ('s1f/roots_?.jsonl', '1', '1'), ('s1g/roots_?.jsonl', '1', '1'), ('c1/roots_?.jsonl', '1', '1'),
                   ('p1/roots_?.jsonl', '1', '0.5625'), ('p2/roots_?.jsonl', '1', '1.96')):
    for r in load(pat):
        if r['cls'] == 'ZERO':
            add(g, ps, r['root'], 'ZERO', r['ys'][:36], r['ys_halfwidth'], (r.get('R0_lo') or '')[:24], r.get('ratio'), 'bisection on sign change of d', r['_f'])
for pat, g, ps in (('g125/deepB_?.jsonl', '1.25', '1'), ('g125/deepHP.jsonl', '1.25', '1')):
    for r in load(pat):
        if r['cls'] in ('ZERO', 'TANGENT'):
            add(g, ps, r['root'], r['cls'], r['ys'][:36], r['ys_halfwidth'], (r.get('R0') or '')[:24], None, 'golden section on depth', r['_f'])
for pat in ('r1d/res_?.jsonl', 'rp1/res.jsonl', 'rp2/res.jsonl'):
    for r in load(pat):
        for z in r['zeros']:
            if z['cls'] == 'ZERO':
                add(r['gamma'], r['pS'], r['root'], 'ZERO(resonant, t=%s)' % z['t'][:10], r['ys'][:36], z['t_halfwidth'], (z.get('R0') or '')[:24], 2.0, 'free coefficient t at a resonant sonic point', r['_f'])
pts125 = [json.loads(l) for l in open(R + '/g125/points_all.jsonl')]
for r in rows:
    if r['gamma'] == '1.25' and r['ratio_D1_other_over_this'] is None:
        near = min((p for p in pts125 if p['root'] == r['root']), key=lambda p: abs(p['ys'] - float(r['y_s'])))
        r['ratio_D1_other_over_this'] = near['ratio']
        r['sonic_point'] = 'node' if near['ratio'] > 0 else 'saddle'
with open(H + '/sonic_scan_solutions.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    for r in sorted(rows, key=lambda r: (r['gamma'], r['pS'], float(r['y_s']))):
        w.writerow(r)
print('wrote', len(rows), 'solutions')
for r in sorted(rows, key=lambda r: (r['gamma'], r['pS'], float(r['y_s']))):
    print(r['gamma'], r['pS'], r['root'], r['cls'], r['y_s'][:30], r['R0'][:14], r['sonic_point'])
