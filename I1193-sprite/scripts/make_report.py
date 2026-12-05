"""Fills report_template.md with the generated tables -> ~/out1193/REPORT.md"""
import re, subprocess
R = '/home/sprite/out1193/'
s = open(R + 'scripts/report_template.md').read()
T = lambda n: open(R + 'results/tables/%s.md' % n).read().rstrip('\n')  # noqa: E731
for k in ('inputs', 'e1_centre', 'e1_horizon', 'e1_mdep', 'e1_reach', 'e2_main', 'e2_scan', 'sigma_main'):
    assert '{{%s}}' % k in s, k
    s = s.replace('{{%s}}' % k, T(k))
# exponents table rows
rows = []
inblock = False
for ln in open(R + 'results/exponents.txt'):
    if ln.startswith('pair'):
        inblock = True
        continue
    if inblock:
        if not ln.strip():
            break
        f = ln.split()
        vals = f[1:]
        if f[0].startswith('3.05->3.04'):
            vals[7] = vals[7] + ' †'
        rows.append('| %s | %s |' % (f[0].replace('->', ' to '), ' | '.join(vals)))
s = s.replace('{{exptable}}', '\n'.join(rows))
s = s.replace('(The last pair in the table, 3.05 to 3.04, has a positive p²+m² entry only because the skipped band holds its maximum there.)', '(† The last pair has a positive p²+m² entry only because the skipped band holds the maximum at the two tilted states.)')
pl = ''.join(l for l in open(R + 'results/planted_D4_D3.7.txt') if not l.startswith('exit')).rstrip('\n')
s = s.replace('{{planted}}', pl)
end = subprocess.check_output(['date', '-u', '+%Y-%m-%d %H:%M']).decode().strip()
s = s.replace('{{END}}', end)
assert '{{' not in s, re.findall(r'\{\{[^}]*\}\}', s)
# American spelling in prose: not in code spans or fenced program output
def amer(line):
    parts = re.split(r'(`[^`]*`)', line)
    out = []
    for i, t in enumerate(parts):
        if i % 2 == 0:
            for a, b in (('centre', 'center'), ('Centre', 'Center'), ('neighbouring', 'neighboring'), ('behaviour', 'behavior')):
                t = t.replace(a, b)
        out.append(t)
    return ''.join(out)
fence = False
lines = []
for ln in s.split('\n'):
    if ln.startswith('```'):
        fence = not fence
        lines.append(ln)
    else:
        lines.append(ln if fence else amer(ln))
s = '\n'.join(lines)
open(R + 'REPORT.md', 'w').write(s)
print('REPORT.md written,', len(s.splitlines()), 'lines,', end)
