import csv, os, re, json, sys, math
RAW = os.path.expanduser('~/Source/choptuik-large-d-raw-push')
rows = [r for r in csv.DictReader(open(os.path.expanduser('~/scratch1222/desk/delta_all_main.csv'))) if r['kind'] == 'direct']

def load_rec(r):
    p, ln = r['source'].rsplit(':', 1)
    L = [l for l in open(os.path.join(RAW, p)) if l.strip()]
    return json.loads(L[int(ln) - 1]), os.path.dirname(os.path.join(RAW, p))

def release_logs(d):
    c = []
    for n in ('tail_release_ls.jsonl', 'release_ls.jsonl', 'tail6b_release_ls.jsonl'):
        c.append(os.path.join(d, n))
    rd = os.path.join(d, 'README.md')
    if os.path.exists(rd):
        t = open(rd).read()
        m = re.search(r'`direct_s.jsonl` is `([^`]+?)/record\.jsonl`', t)
        if m:
            run = os.path.join(RAW, m.group(1)); c.append(os.path.join(run, 'tail', 'release_ls.jsonl'))
        m = re.search(r'`direct_s.jsonl` is `record.jsonl` of `([^`]+)`', t)
        if m:
            run = os.path.join(RAW, m.group(1)); c.append(os.path.join(run, 'tail', 'release_ls.jsonl'))
    c.append(os.path.join(os.path.dirname(d), 'tail', 'release_ls.jsonl'))
    c.append(os.path.join(d, 'tail', 'release_ls.jsonl'))
    return [x for x in c if os.path.exists(x)]

def terms(rec, log):
    pend = {}
    for l in open(log):
        if not l.strip(): continue
        o = json.loads(l)
        if o.get('done'):
            pend[o['harm']] = abs(o.get('dDelta_full') or 0.0)
    per = {int(k[1:]): v['change'] for k, v in rec['per_harmonic'].items() if v['change'] != 0}
    ks = sorted(pend)
    t, run = [], []   # same run rule as ladder_record.py
    for k in ks:
        if k in per:
            if run: t.append(max(run)); run = []
            t.append((k, pend[k]))
        else:
            run.append((k, pend[k]))
    if run: t.append(max(run, key=lambda x: x[1]))
    t = [x if isinstance(x, tuple) else (None, x) for x in t]
    return pend, per, t

if __name__ == '__main__':
    bad = 0
    for r in rows:
        rec, d = load_rec(r)
        logs = release_logs(d)
        if not logs: print('NOLOG', r['D']); continue
        pend, per, t = terms(rec, logs[0])
        ps = sum(v for _, v in t)
        # remainder
        kc = sorted(per)
        rem = 0.0
        if len(kc) >= 2:
            c1, c2 = abs(per[kc[-2]]), abs(per[kc[-1]])
            if c1 > 0 and c2 < c1:
                rr = c2 / c1; rem = c2 * rr / (1 - rr)
        pred = ps + rem
        if abs(pred - rec['err_tail']) > 1e-3 * abs(rec['err_tail']) + 1e-60:
            bad += 1
            print('MISMATCH', r['D'], rec['err_tail'], pred, logs[0][len(RAW):])
    print('mismatches', bad, 'of', len(rows))
