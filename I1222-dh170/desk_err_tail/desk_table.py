"""Desk table for #1222 order step 2: every direct ladder row of delta_all.csv (origin/main), its err_tail,
the solve the err_tail came from, the stop type, what is stored, the predicted R-At-style wall time on dh170."""
import csv, os, re, json, glob, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from tail_terms import RAW, rows, load_rec, release_logs

# far rows with a Newton-Krylov (GCR) tail: nk.jsonl folders, the log the record's pending terms came from
GCR = {10000.0: ('I1098-dh170/ladder/D10000/tail_a', None),
       20000.0: ('I1098-mm5/ladder/D20000/tail_nk', None),
       32000.0: ('I1098-dh610/ladder/D32000/tail', None),
       50000.0: ('I1098-mm5/ladder/D50000/tail', 'I1146-mm5/h19fix2')}
TRACKED_PC = set(subprocess.run(['git', '-C', RAW, 'ls-files', '*_pc.npz'], capture_output=True, text=True).stdout.split())

def all_logs(d, first):
    L = [first]
    for n in sorted(os.listdir(d)):
        if n.endswith('release_ls.jsonl') and os.path.join(d, n) != first: L.append(os.path.join(d, n))
    return L

def terms_from(rec, logs):
    pend, where = {}, {}
    for lg in logs:
        for l in open(lg):
            if not l.strip(): continue
            o = json.loads(l)
            if o.get('done'):
                pend[o['harm']] = abs(o.get('dDelta_full') or 0.0); where[o['harm']] = (os.path.relpath(lg, RAW), o.get('outer'))
    per = {int(k[1:]): v['change'] for k, v in rec['per_harmonic'].items() if v['change'] != 0}
    t, run = [], []
    for k in sorted(pend):
        if k in per:
            if run: t.append(max(run, key=lambda x: x[1])); run = []
            t.append((k, pend[k]))
        else: run.append((k, pend[k]))
    if run: t.append(max(run, key=lambda x: x[1]))
    kc = sorted(per); rem = 0.0
    if len(kc) >= 2:
        c1, c2 = abs(per[kc[-2]]), abs(per[kc[-1]])
        if c1 > 0 and c2 < c1: r = c2 / c1; rem = c2 * r / (1 - r)
    return t, rem, where

def nk_solve(nkpath, k, dd):
    best = None; pcs = []
    for l in open(nkpath):
        o = json.loads(l)
        if o.get('event') == 'pc_formed': pcs.append(o['kfreeze'])
        if o.get('event') == 'solve' and o.get('tag', '').startswith(f'h{k} outer') and 'target' in o['tag']:
            if abs(abs(o['dDelta']) - dd) <= 2e-3 * dd + 1e-60: best = dict(o, pc_k=pcs[-1] if pcs else None)
    return best

out = []
for r in rows:
    D = float(r['D']); rec, d = load_rec(r)
    logs = release_logs(d)
    row = dict(D=r['D'], M=rec.get('M'), ks=rec.get('ks'), err=r['err'], err_tail=rec.get('err_tail'), err_sum=rec.get('err_sum'), source=r['source'])
    if not logs:
        row.update(note='no release log in the raw tree (D 1414 is I1088-dh610 direct_s.jsonl:3)', cls='unknown'); out.append(row); continue
    if D in GCR:
        tl = os.path.join(RAW, GCR[D][0], 'release_ls.jsonl'); extra = []
        if GCR[D][1]: extra = [os.path.join(RAW, GCR[D][1], 'release_ls.jsonl')]
        if D == 20000.0: extra = [os.path.join(d, 'tail_nk_release_ls.jsonl')]
        base = [os.path.join(d, 'tail_release_ls.jsonl')] if D == 20000.0 else [tl]
        lg = base + extra
    else:
        lg = all_logs(d, logs[0]) if os.path.basename(logs[0]).endswith('release_ls.jsonl') and os.path.dirname(logs[0]) == d else [logs[0]]
    t, rem, where = terms_from(rec, lg)
    if rec.get('err_tail') and abs(sum(v for _, v in t) + rem - rec['err_tail']) > 2e-3 * rec['err_tail'] and D not in GCR:
        # a record assembled from one of several logs of its folder: take the first single log or pair that reproduces it
        cand = [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith('release_ls.jsonl')] + logs
        tried = [[c] for c in cand] + [[a, b] for a in cand for b in cand if a != b]
        for c in tried:
            t2, rem2, w2 = terms_from(rec, c)
            if abs(sum(v for _, v in t2) + rem2 - rec['err_tail']) <= 2e-3 * rec['err_tail']:
                t, rem, where, lg = t2, rem2, w2, c; break
    ps = sum(v for _, v in t)
    row.update(pend_sum=ps, rem=rem, repro=ps + rem)
    dom = max(t, key=lambda x: x[1]) if t else (None, 0.0)
    row.update(dom_k=dom[0], dom_val=dom[1], dom_kind='pending' if dom[1] >= rem else 'remainder')
    row['cls'] = 'GCR' if D in GCR else 'qq-LU'
    if D in GCR:
        nk = os.path.join(RAW, GCR[D][0], 'nk.jsonl')
        if GCR[D][1]: nk = os.path.join(RAW, GCR[D][1], 'nk.jsonl')
        s = nk_solve(nk, dom[0], dom[1]) if dom[0] else None
        if D == 50000.0:  # err_tail is the geometric remainder from the h17 and h19 changes (fix log: h21 1.51e-28 pending)
            row['dom_kind'] = 'remainder'; row['dom_val'] = rem; row['dom_k'] = '17,19'
            s = nk_solve(os.path.join(RAW, GCR[D][0], 'nk.jsonl'), 19, 4.1075259205030127e-26)
        if s:
            row.update(tag=s['tag'], products=s['products'], res=s['res'], central=s['central'], pc_k=s['pc_k'], solve_s=s['s'])
        folder = os.path.dirname(nk)
        pcs = sorted(os.path.relpath(x, RAW) for x in glob.glob(folder + '/*_pc.npz'))
        row['pc_stored'] = ', '.join(sorted({re.search(r'_h(\d+)_', os.path.basename(p)).group(1) for p in pcs if re.search(r'_h(\d+)_', os.path.basename(p))})) if pcs else 'none'
        row['pc_in_git'] = all(p in TRACKED_PC for p in pcs) and bool(pcs)
    else:
        row.update(pc_stored='none', pc_in_git=False)
    st = r['state']; row['state_ok'] = os.path.exists(os.path.join(RAW, st))
    row['run_states'] = len(glob.glob(os.path.dirname(lg[0]) + '/release_ls_h*_D*.npz')) if os.path.dirname(lg[0]) != d else 0
    out.append(row)
json.dump(out, open(os.path.expanduser('~/scratch1222/desk/desk_rows.json'), 'w'), indent=1, default=str)
bad = [o for o in out if o.get('repro') is not None and abs(o['repro'] - o['err_tail']) > 2e-3 * o['err_tail']]
print(len(out), 'rows; not reproduced', [(o['D'], o['err_tail'], o['repro']) for o in bad])
for o in out:
    if o['cls'] == 'GCR': print({k: o.get(k) for k in ('D','err','err_tail','pend_sum','rem','dom_k','dom_val','dom_kind','tag','products','res','central','pc_k','pc_stored','state_ok')})
