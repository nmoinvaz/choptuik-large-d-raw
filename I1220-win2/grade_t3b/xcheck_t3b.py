"""xcheck_M.csv: per D, the first full step's dDelta_full of the M 48 h13 re-converge (the term err_xcheck_M),
the saved states' Delta(M 48 h13) - Delta(M 32 h13), and their ratio. Same readers as grade_t3b.py.
    python xcheck_t3b.py RAW GRID OUT.csv
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade_t3b as g

raw, gridp, out = sys.argv[1:4]
grid, summ, dl_all, ms, starts = g.load(raw, gridp)
cols = ('D', 'first_step_dDelta_full', 'err_xcheck_M', 'err_sum', 'xcheck_over_err_sum',
        'saved_state_shift', 'abs_saved_state_shift', 'abs_shift_over_abs_first_step')
n = 0
with open(out, 'w', encoding='utf8', newline='\n') as f:
    f.write(','.join(cols) + '\n')
    for d in dl_all:
        m = ms[d]
        r = m.get('rec')
        dd, sh = m.get('tail_h13_dD0'), m.get('h13_shift')
        if r is None or dd is None or sh is None:
            f.write('%s,,,,,,,\n' % d)
            continue
        ex, es = r['err_xcheck_M'], r['err_sum']
        f.write('%s,%.17e,%.17e,%.17e,%.6f,%.17e,%.17e,%.6e\n' % (d, dd, ex, es, ex / es, sh, abs(sh), abs(sh) / abs(dd)))
        n += 1
print('rows with all three values: %d of %d' % (n, len(dl_all)))
