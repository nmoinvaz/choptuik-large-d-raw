#!/usr/bin/env python3
"""t3b's independent grader for the #1220 loop of full solves (chain start -> full solve).

Reads the stored run folders of I1220-win2 directly. Imports none of grade_below216.py,
grade_1220b.py or grade_loop_1220.sh; no solve is run. Rules are criteria.md sections 16-27,
re-coded here from their text.

  python grade_t3b.py RAW_DIR GRID_CSV [--d=92.0,...] [--mutate=steps|F|err|guess|iters] [--table=OUT.tsv]
"""
import sys, os, re, json, csv, glob
import numpy as np
from mpmath import mp, mpf
mp.dps = 60

S2_LIMIT = {5: 5, 7: 5, 9: 4, 11: 4, 13: 6}     # D 150's chain-started steps (3, 3, 2, 2, 4) + 2
B2A_F = 1e-48          # final octo-double max|F|
B2C_GATE = 1e-64       # ks gate's last residual change
B2D_RATIO = 0.5        # err_xcheck_M / err_sum
B3_ERR = 1e-19         # err_sum
R2_ITERS = 3           # jump iterations
G_FACTOR = 10.0        # start distance vs its D-neighbours' median (see g_limit)
PARTS = ('zh', 'zl', 'z2', 'z3', 'z4', 'z5', 'z6', 'z7')
ERR_TERMS = ('err_resid', 'err_tail', 'err_xcheck_M', 'err_steps', 'err_ks', 'err_kc', 'err_kt', 'err_arith')


def last_json(path):
    with open(path, encoding='utf8') as f:
        lines = [l for l in f.read().splitlines() if l.strip()]
    return json.loads(lines[-1])


def text(path):
    with open(path, encoding='utf8', errors='replace') as f:
        return f.read()


def state_delta(path):
    z = np.load(path)
    return sum((mpf(float(z[k][-1])) for k in PARTS), mpf(0))


def measure(raw, dstr):
    """All numbers the rules need, from the run folder; missing pieces become None."""
    base = os.path.join(raw, 'D%s_chain' % dstr)
    m = {'D': dstr, 'base': base}
    if not os.path.isdir(base):
        m['missing'] = 'no folder'
        return m
    rec_path = os.path.join(base, 'record.jsonl')
    if os.path.exists(rec_path):
        r = last_json(rec_path)
        m['rec'] = r
    jl = text(os.path.join(base, 'jump', 'jump.log'))
    s = re.search(r'start: max \|F\| ([0-9.e+\-]+), Delta ([0-9.]+)', jl)
    c = re.search(r'^  converged; Delta ([0-9.]+)', jl, re.M)
    m['jump_iters'] = len(re.findall(r'^  it \d+: \|F\|', jl, re.M))
    m['jump_converged'] = c is not None
    m['start_F'] = float(s.group(1)) if s else None
    m['start_dist'] = float(mpf(s.group(2)) - mpf(c.group(1))) if (s and c) else None
    gl = text(os.path.join(base, 'jump', 'ks_gate.log'))
    ch = re.findall(r'residual change ([0-9.e+\-]+)', gl)
    m['gate_last'] = float(ch[-1]) if ch else None
    m['gate_ks'] = (re.findall(r'^gate ks (\d+)', gl, re.M) or [None])[-1]
    rl = text(os.path.join(base, 'run.log'))
    m['rc_h5_11'] = re.search(r'^rls h5-h11 rc 0\b', rl, re.M) is not None
    m['rc_h13'] = re.search(r'^rls h13 rc 0\b', rl, re.M) is not None
    m['rc_kstar'] = re.search(r'^kstar rc 0\b', rl, re.M) is not None
    m['rc_tail'] = re.search(r'^tail rc 0\b', rl, re.M) is not None
    m['ends'] = re.search(r'^end ', rl, re.M) is not None
    steps = {}
    for sub in ('rls', 'rls13'):
        p = os.path.join(base, sub, 'rls.log')
        if os.path.exists(p):
            for h, k in re.findall(r'^  h(\d+) outer (\d+): target \|F\|', text(p), re.M):
                steps[int(h)] = max(steps.get(int(h), 0), int(k) + 1)
    m['steps'] = steps
    tj = os.path.join(base, 'tail', 'release_ls.jsonl')
    if os.path.exists(tj):
        rows = [json.loads(l) for l in text(tj).splitlines() if l.strip()]
        m['tail_F_last'] = rows[-1]['F'] if rows else None
        h13 = [x for x in rows if x.get('harm') == 13 and x.get('outer') == 0]
        m['tail_h13_dD0'] = h13[0]['dDelta_full'] if h13 else None
    if 'rec' in m:
        sp = os.path.join(base, 'tail', m['rec']['state'])
        m['state_delta'] = state_delta(sp) if os.path.exists(sp) else None
        a = os.path.join(base, 'rls13', 'release_ls_h13_D%s000.npz' % ('%.4f' % float(dstr))[:-3])
        b = os.path.join(base, 'tail', 'release_ls_h13_D%s000.npz' % ('%.4f' % float(dstr))[:-3])
        if os.path.exists(a) and os.path.exists(b):
            m['h13_shift'] = float(state_delta(b) - state_delta(a))
    return m


def grid_rows(path):
    out = {}
    with open(path, encoding='utf8', newline='') as f:
        for row in csv.DictReader(f):
            out[float(row['D_str'])] = row
    return out


def g_limit(dstr, starts):
    """G: start distance <= G_FACTOR x median |start distance| of the (up to 4) nearest other D."""
    d = float(dstr)
    others = sorted((abs(float(k) - d), abs(v)) for k, v in starts.items() if float(k) != d and v is not None)
    near = sorted(v for _, v in others[:4])
    if not near:
        return None
    med = (near[len(near) // 2 - 1] + near[len(near) // 2]) / 2 if len(near) % 2 == 0 else near[len(near) // 2]
    return G_FACTOR * med


def grade(m, grid, starts, mutate=None):
    """Return (list of (rule, ok, text))."""
    res = []
    def add(rule, ok, txt):
        res.append((rule, bool(ok), txt))
    if 'missing' in m:
        add('FILES', False, m['missing'])
        return res
    r = m.get('rec')
    iters = m['jump_iters'] + (3 if mutate == 'iters' else 0)
    add('R2', m['jump_converged'] and iters <= R2_ITERS, '%d jump iterations (limit %d)' % (iters, R2_ITERS))
    gl = m['gate_last']
    add('R3', m['gate_ks'] is not None and gl is not None and gl <= B2C_GATE,
        'gate ks %s, last residual change %s (bar %g)' % (m['gate_ks'], gl, B2C_GATE))
    sd = m['start_dist']
    if sd is not None and mutate == 'guess':
        sd = sd * 1e3
    lim = g_limit(m['D'], starts)
    add('G', sd is not None and lim is not None and abs(sd) <= lim,
        'start distance %s vs limit %s (%gx the median of its nearest 4 D)' % (
            '%.3e' % sd if sd is not None else None, '%.3e' % lim if lim else None, G_FACTOR))
    steps = dict(m['steps'])
    if mutate == 'steps':
        steps = {h: k + 3 for h, k in steps.items()}
    bad = [h for h in S2_LIMIT if steps.get(h) is None or steps[h] > S2_LIMIT[h]]
    add('S2', not bad, 'steps ' + ' '.join('h%d %s' % (h, steps.get(h)) for h in S2_LIMIT) +
        ' (limits ' + ' '.join(str(S2_LIMIT[h]) for h in S2_LIMIT) + ')' + (' over: h' + ',h'.join(map(str, bad)) if bad else ''))
    add('S3', m['rc_h5_11'] and m['rc_h13'] and m['ends'] and m['rc_tail'],
        'h5-h11 rc0 %s, h13 rc0 %s, tail rc0 %s, end %s' % (m['rc_h5_11'], m['rc_h13'], m['rc_tail'], m['ends']))
    if r is None:
        add('REC', False, 'no record.jsonl')
        return res
    D = float(m['D'])
    dl = mpf(r['Delta'])
    if D in grid:
        g = grid[D]
        dd = abs(dl - mpf(g['Delta_pred']))
        E = mpf(g['E'])
        add('B1', dd <= E, '|direct - grid| %s vs E %s (%.3f of E)' % (mp.nstr(dd, 4), mp.nstr(E, 4), float(dd / E)))
    else:
        add('B1', True, 'skip B1 (no grid row at D %s)' % m['D'])
    F = r['F_final']
    if mutate == 'F':
        F = F * 1e20
    add('B2a', F <= B2A_F, 'final od max|F| %.3e (bar %g); jsonl last F %.3e' % (F, B2A_F, m.get('tail_F_last') or float('nan')))
    add('B2b', m['rc_kstar'], 'kstar rc 0 %s' % m['rc_kstar'])
    add('B2c', gl is not None and gl <= B2C_GATE, 'gate last change %s (bar %g)' % (gl, B2C_GATE))
    es = r['err_sum']
    if mutate == 'err':
        es = es * 1e3
    ex = r['err_xcheck_M']
    add('B2d', ex / es >= B2D_RATIO, 'err_xcheck_M %.4e / err_sum %.4e = %.3f (bar %g)' % (ex, es, ex / es, B2D_RATIO))
    add('B3', es <= B3_ERR, 'err_sum %.4e (bar %g)' % (es, B3_ERR))
    # cross-checks on the record itself (rebuilt from the run files)
    sdl = m.get('state_delta')
    add('X1', sdl is not None and abs(sdl - dl) <= mpf('1e-39'),
        'record Delta vs the final state\'s parts: %s' % (mp.nstr(abs(sdl - dl), 3) if sdl is not None else 'no state'))
    tot = sum(r[k] for k in ERR_TERMS if r.get(k) is not None)
    add('X2', abs(tot - r['err_sum']) <= 1e-12 * r['err_sum'],
        'sum of the err terms %.6e vs err_sum %.6e' % (tot, r['err_sum']))
    dd0 = m.get('tail_h13_dD0')
    add('X3', dd0 is not None and abs(abs(dd0) - ex) <= 1e-3 * ex,
        'err_xcheck_M %.4e vs |tail h13 outer-0 dDelta_full| %s' % (ex, '%.4e' % abs(dd0) if dd0 is not None else None))
    return res


def summary_line(m, res):
    r = m.get('rec')
    fails = [x for x, ok, _ in res if not ok]
    rec = '%s %r' % (r['Delta'], r['err_sum']) if r else 'norecord'
    return '%s	%s	jump_iterations %s	FAIL %s' % (m['D'], rec, m.get('jump_iters'), ' '.join(fails) if fails else 'none')


def load(raw, gridp, only=None):
    grid = grid_rows(gridp)
    summ = [l.split('	') for l in text(os.path.join(raw, 'loop', 'grade', 'summary.tsv')).splitlines() if l and l[0].isdigit()]
    dl_all = [s[0] for s in summ]
    ms = {d: measure(raw, d) for d in dl_all}
    starts = {d: ms[d].get('start_dist') for d in dl_all}
    return grid, summ, dl_all, ms, starts


def main(argv):
    raw, gridp = argv[0], argv[1]
    opts = dict(a[2:].split('=', 1) for a in argv[2:] if a.startswith('--') and '=' in a)
    grid, summ, dl_all, ms, starts = load(raw, gridp)
    dl = opts['d'].split(',') if 'd' in opts else dl_all
    return ms, [(d, grade(ms[d], grid, starts, opts.get('mutate'))) for d in dl], summ


if __name__ == '__main__':
    ms, out, summ = main(sys.argv[1:])
    for d, res in out:
        fails = [r for r, ok, _ in res if not ok]
        print('D %s: %s' % (d, 'FAIL ' + ' '.join(fails) if fails else 'PASS'))
        for r, ok, t in res:
            print('  %-4s %s %s' % (r, 'ok  ' if ok else 'FAIL', t))
