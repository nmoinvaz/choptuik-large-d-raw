"""Print tables for REPORT.md from the raw jsonl."""
import json, glob, os, collections
R = os.path.expanduser('~/outac30/raw')


def load(pat):
    out = []
    for fn in sorted(glob.glob(R + '/' + pat)):
        for l in open(fn):
            try:
                r = json.loads(l)
            except Exception:
                continue
            r['_f'] = os.path.relpath(fn, R)
            out.append(r)
    return out


print('## refined sign candidates (gamma = 1, pS = 1) and deep minima')
rows = []
for pat in ('s1e/roots_?.jsonl', 's1f/roots_?.jsonl', 's1g/roots_?.jsonl', 'c1/roots_?.jsonl', 's1d/roots_S?.jsonl'):
    rows += load(pat)
seen = set()
for r in sorted(rows, key=lambda r: float(r['ys'])):
    key = (r['root'], r['cls'], r['ys'][:16])
    if key in seen:
        continue
    seen.add(key)
    print('%s %-4s y_s = %-34s +-%.1e  R0 = %-22s ratio %7.4f  start %s  [%s]' % (r['root'], r['cls'], r['ys'][:34], r['ys_halfwidth'], (r.get('R0_lo') or '')[:20], r.get('ratio') or float('nan'), [s[:3] for s in r['start_status']], r['_f']))

print('\n## gamma = 1.25 refined candidates and deep minima')
rows = load('g125/roots_?.jsonl') + load('g125/roots_HP.jsonl') + load('g125/roots_S.jsonl') + load('g125/deepB_?.jsonl') + load('g125/deepHP.jsonl')
for r in rows:
    if 'cls' not in r:
        continue
    print('%s %-8s y_s = %-34s +-%.1e  R0 = %-22s [%s]' % (r['root'], r['cls'], r['ys'][:34], r['ys_halfwidth'], (r.get('R0_lo') or r.get('R0') or '')[:20], r['_f']))

print('\n## resonant sonic points (res stage)')
for pat in ('r1d/res_?.jsonl', 'rp1/res.jsonl', 'rp2/res.jsonl', 'rg125/res.jsonl'):
    for r in load(pat):
        print('%-16s gamma %s pS %s root %s m %2d y_s %-24s compat %.1e %s zeros %s' % (r['_f'], r['gamma'], r['pS'], r['root'], r['m'], r['ys'][:22], r['compat'], 'COMPATIBLE' if r['compatible'] else 'incompatible', [(z['cls'], z['t'][:10]) for z in r['zeros']]))

print('\n## scans')
for name in ('s1d', 'p1', 'p2', 'g125', 'w1', 'c1'):
    fn = '%s/%s/points_all.jsonl' % (R, name)
    if not os.path.exists(fn):
        continue
    pts = [json.loads(l) for l in open(fn)]
    c = collections.Counter((r['root'], r['status']) for r in pts)
    ys = [r['ys'] for r in pts]
    print(name, 'rows', len(pts), 'y_s %.4f..%.4f' % (min(ys), max(ys)), dict(c), 'gamma', pts[0].get('gamma'), 'pS', pts[0].get('pS'))
    nr = [r['ys'] for r in pts if r['status'] == 'noroot']
    if nr:
        print('   noroot (discriminant < 0): y_s %.4f..%.4f, %d grid points' % (min(nr), max(nr), len(nr)))
    cp = collections.defaultdict(list)
    for r in pts:
        if r['status'] == 'capped' or (r['status'] == 'breakdown' and r.get('steps', 0) >= 1499):
            cp[r['root']].append(r['ys'])
    for k, v in cp.items():
        print('   capped on root %s: %d points, y_s %.4f..%.4f' % (k, len(v), min(v), max(v)))
