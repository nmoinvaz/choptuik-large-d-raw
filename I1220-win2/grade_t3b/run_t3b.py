"""Driver: grade all D of summary.tsv, run the controls, diff against summary.tsv; write OUT/."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade_t3b as g

raw, gridp, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
grid, summ, dl_all, ms, starts = g.load(raw, gridp)
theirs = {s[0]: s for s in summ}
lines, diffs, rows, allg = [], [], [], []
for d in dl_all:
    res = g.grade(ms[d], grid, starts)
    lines.append(g.summary_line(ms[d], res))
    allg.append('D %s: %s\n' % (d, 'PASS' if all(ok for _, ok, _ in res) else 'FAIL ' + ' '.join(r for r, ok, _ in res if not ok)) +
                ''.join('  %-4s %s %s\n' % (r, 'ok  ' if ok else 'FAIL', t) for r, ok, t in res))
    mine = set(r for r, ok, _ in res if not ok)
    t = theirs[d]
    tf = set(re.findall(r'\bB\d[a-d]?\b|\bR\d\b|\bS\d\b|\bG\b|\bFILES\b', t[3].replace('FAIL', ' ')))
    rec_t = t[1].split()
    r = ms[d].get('rec')
    drow = []
    if r and (rec_t[0] != r['Delta'] or rec_t[1] != repr(r['err_sum'])):
        drow.append('record differs: mine %s %r vs theirs %s' % (r['Delta'], r['err_sum'], t[1]))
    if t[2] != 'jump_iterations %d' % ms[d]['jump_iters']:
        drow.append('jump iterations: mine %d vs theirs %s' % (ms[d]['jump_iters'], t[2]))
    mine_noG = mine - {'G'}
    if mine_noG != tf:
        drow.append('fail set: mine %s vs theirs %s' % (sorted(mine_noG) or 'none', sorted(tf) or 'none'))
    if 'G' in mine:
        drow.append('G fails in mine only (theirs excludes G from FAIL): ' + [t for r_, ok, t in res if r_ == 'G'][0])
    if drow:
        diffs.append((d, drow))
    rows.append((d, ms[d]['start_dist'], ms[d]['jump_iters'], ms[d]['steps'], r and r['err_sum'], r and r['F_final'], ms[d].get('h13_shift')))
with open(os.path.join(out, 'summary_t3b.tsv'), 'w', encoding='utf8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
with open(os.path.join(out, 'diff_vs_summary.txt'), 'w', encoding='utf8') as f:
    f.write('# D where t3b\'s verdict (or a compared field) differs from loop/grade/summary.tsv: %d of %d\n' % (len(diffs), len(dl_all)))
    for d, drow in diffs:
        f.write('D %s\n' % d)
        for x in drow:
            f.write('  ' + x + '\n')
with open(os.path.join(out, 'measures.tsv'), 'w', encoding='utf8', newline='\n') as f:
    f.write('D\tstart_dist\tjump_iters\tsteps_h5\th7\th9\th11\th13\terr_sum\tF_final\th13_realized_shift\n')
    for d, sd, it, st, es, F, sh in rows:
        f.write('\t'.join(str(x) for x in (d, sd, it, *[st.get(h) for h in (5, 7, 9, 11, 13)], es, F, sh)) + '\n')
with open(os.path.join(out, 'grades.txt'), 'w', encoding='utf8', newline='\n') as f:
    f.write(''.join(allg))
if len(sys.argv) > 4:
    import csv
    from mpmath import mpf, mp
    mp.dps = 60
    with open(os.path.join(out, 'chain_row_compare.txt'), 'w', encoding='utf8', newline='\n') as f:
        f.write('# direct (record Delta) minus the chain_fit row of delta_all.csv, against that row\'s err\n')
        for r in csv.DictReader(open(sys.argv[4], encoding='utf8')):
            if r['kind'] == 'chain_fit' and r['D'] in ms:
                rec = ms[r['D']].get('rec')
                if rec:
                    dd = mpf(rec['Delta']) - mpf(r['Delta'])
                    f.write('D %s\tdirect-row %s\trow err %s\tratio %s\n' % (r['D'], mp.nstr(dd, 4), r['err'], mp.nstr(abs(dd) / mpf(r['err']), 3)))
npass = sum(1 for l in lines if l.endswith('FAIL none'))
print('graded', len(dl_all), 'PASS', npass, 'FAIL', len(dl_all) - npass, 'differences', len(diffs))
