# Numbers of the run from rii_m320_block (JSON rows) and rii_m320_block.log; usage (in this folder): python -I score.py
import json, re
from mpmath import mp, mpf
mp.dps = 30
rows = [json.loads(l) for l in open('rii_m320_block')]
fac = rows[0]
st = [r for r in rows if r.get('kind') == 'step']
res = [r for r in rows if r.get('kind') == 'result'][0]
cmp_ = [r for r in rows if r.get('kind') == 'compare'][0]
log = open('rii_m320_block.log').read()
m = re.search(r'([\d.]+) real\s+([\d.]+) user\s+([\d.]+) sys', log)
real, user, sysc = (float(m.group(i)) for i in (1, 2, 3))
rss = int(re.search(r'(\d+)\s+maximum resident', log).group(1))
foot = int(re.search(r'(\d+)\s+peak memory footprint', log).group(1))
nw = re.findall(r'newton (\d+): \|F\| (\S+) -> (\S+), dDelta (\S+) \((\d+) s\)', log)
secs = [r['sec'] for r in st]
lam = mpf(res['lam']); gam = mpf(res['gamma'])
print('lam', res['lam'][:24], 'gamma', res['gamma'][:24], '1/lam', mp.nstr(1 / lam, 22), 'residual %.3e' % res['residual'], 'steps', res['steps'])
print('lam - sigma 9.03959: %s' % mp.nstr(lam - mpf('9.03959'), 6))
print('iteration seconds', secs, 'evals', [r['evals'] for r in st], 'corrections', ['%.3e' % r['corr'] for r in st])
print('factor %.1f s, ratio to W5 40,878: %.3f, to W40 41,811: %.3f; pivots %.3e .. %.3e' % (fac['sec'], fac['sec'] / 40878, fac['sec'] / 41811, fac['pmin'], fac['pmax']))
print('newton', [(a[0], a[1], a[2], a[3], a[4]) for a in nw])
fstamp = int(re.search(r'\[\s*(\d+) s\] M\(sigma\)', log).group(1))
print('residual check %.1f s (result stamp %.1f, factor stamp %d, iterations %.1f)' % (res['sec'] - fstamp - sum(secs), res['sec'], fstamp, sum(secs)))
print('wall %.2f s (%.2f h), user %.0f sys %.0f, cores %.2f, max rss %.3f GB, peak footprint %.3f GB' % (real, real / 3600, user, sysc, (user + sysc) / real, rss / 1e9, foot / 1e9))
print('compare lam_before', cmp_['lam_before'][:24], 'lam_after', cmp_['lam_after'][:24], 'dlam %.3e dgamma %.3e steps %d' % (cmp_['dlam'], cmp_['dgamma'], cmp_['steps']))
