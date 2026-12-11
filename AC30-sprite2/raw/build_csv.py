"""Flatten the raw jsonl of the sonic scan into the CSVs in ~/outac30 (run: python3 build_csv.py)."""
import json, os, glob, csv

H = os.path.expanduser('~/outac30')
R = H + '/raw'


def rows(pattern):
    out = []
    for fn in sorted(glob.glob(pattern)):
        for l in open(fn):
            r = json.loads(l)
            r['_file'] = os.path.relpath(fn, R)
            out.append(r)
    return out


def write(fn, rs, first):
    keys = list(first)
    for r in rs:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(fn, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(keys)
        for r in rs:
            w.writerow(['' if r.get(k) is None else r.get(k) for k in keys])
    print('wrote', fn, len(rs), 'rows')


pts = []
for d, label in (('s1d', 'g1_pS1_y0.4-8'), ('p1', 'g1_pS0.5625'), ('p2', 'g1_pS1.96'), ('g125', 'g1.25_pS1'), ('c1', 'g1_y0.985-1.02'), ('w1', 'g1_y8-24'), ('lo1', 'g1_y0.1-0.4')):
    fn = '%s/%s/points_all.jsonl' % (R, d)
    if os.path.exists(fn):
        for l in open(fn):
            r = json.loads(l); r['scan'] = label; r['_file'] = '%s/points_all.jsonl' % d
            pts.append(r)
write(H + '/sonic_scan_points.csv', pts, ['scan', 'gamma', 'pS', 'i', 'ys', 'ws', 'root', 'status', 'sign', 'd', 'L', 'ratio', 'kind', 'resonant', 'nearres', 'yb', 'ya_used', 'R0', 'late', 'steps', 'secs'])

roots = []
for d in ('s1e', 's1f', 's1g', 'p1', 'p2', 'g125', 'c1', 's1d'):
    for r in rows('%s/%s/roots_*.jsonl' % (R, d)):
        if r['_file'].endswith('roots_all.jsonl'):
            continue
        r['scan'] = d
        roots.append(r)
write(H + '/sonic_scan_roots.csv', roots, ['scan', 'root', 'cls', 'ys', 'ys_halfwidth', 'R0_lo', 'R0_hi', 'ratio', 'ys_lo', 'ys_hi', 'status_lo', 'status_hi', 'd_lo', 'd_hi', 'dmax', 'iters', 'bits', 'n'])

res = []
for d in ('r1d', 'rp1', 'rp2', 'rg125', 'rc1'):
    for r in rows('%s/%s/res*.jsonl' % (R, d)):
        z = r.pop('zeros', [])
        r['n_zeros'] = len(z)
        r['zero_t'] = ';'.join(x['t'][:20] for x in z)
        r['zero_cls'] = ';'.join(x['cls'] for x in z)
        r['zero_R0'] = ';'.join((x.get('R0') or '')[:20] for x in z)
        r['run'] = d
        res.append(r)
write(H + '/sonic_scan_res.csv', res, ['run', 'gamma', 'pS', 'root', 'm', 'ys', 'ws', 'ratio', 'compat', 'compatible', 'sig_min', 'sig_mid', 'n_zeros', 'zero_t', 'zero_cls', 'zero_R0', 'c_m_plus', 'c_m_minus'])

deep = []
for pat in ('g125/deep*.jsonl', 's1d/deep*.jsonl'):
    for r in rows(pat):
        if 'cls' in r:
            r['side'] = str(r.get('side'))
            deep.append(r)
write(H + '/sonic_scan_deep.csv', deep, ['_file', 'root', 'cls', 'ys', 'ys_halfwidth', 'status', 'd', 'yb', 'R0', 'f_min', 'side', 'iters', 'bits', 'n'])
