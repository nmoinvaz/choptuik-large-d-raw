"""Controls: each mutation of one input must make the grader fail the rule it targets (D 78, 92, 120)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade_t3b as g

raw, gridp, outp = sys.argv[1:4]
grid, summ, dl_all, ms, starts = g.load(raw, gridp)
target = {'steps': 'S2', 'F': 'B2a', 'err': 'B2d', 'guess': 'G', 'iters': 'R2'}
desc = {'steps': 'outer steps + 3', 'F': 'final F x 1e20', 'err': 'err_sum x 1e3', 'guess': 'start distance x 1e3', 'iters': 'jump iterations + 3'}
ok_all = True
lines = []
for mut in (None, 'steps', 'F', 'err', 'guess', 'iters'):
    lines.append('=== %s' % (desc[mut] if mut else 'no mutation'))
    for d in ('78.0', '92.0', '120.0'):
        res = g.grade(ms[d], grid, starts, mut)
        fails = [r for r, ok, _ in res if not ok]
        fired = (target[mut] in fails) if mut else (not fails)
        ok_all &= fired
        lines.append('D %s: %s; fails %s; target %s %s' % (d, 'PASS' if not fails else 'FAIL', ' '.join(fails) or 'none',
                                                         target.get(mut, '-'), 'FIRED' if (fired and mut) else ('ok' if fired else 'DID NOT FIRE')))
        for r, ok, t in res:
            if not ok:
                lines.append('    %s %s' % (r, t))
lines.append('ALL CONTROLS FIRE' if ok_all else 'A CONTROL DID NOT FIRE')
open(outp, 'w', encoding='utf8', newline='\n').write('\n'.join(lines) + '\n')
print(lines[-1])
sys.exit(0 if ok_all else 1)
