# Numbers of the run from rii_m320_block (JSON rows) and rii_m320_block.log; usage: python -I score.py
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
nw = re.findall(r'newton (\d+): \|F\| (\S+) -> (\S+), dDelta (\S+) \((\d+) s\)', log)
secs = [r['sec'] for r in st]
lam = mpf(res['lam']); gam = mpf(res['gamma'])
lam_mm5 = mpf('8.7745492982671458771'); gam_mm5 = mpf('0.11396596748251062839')
gam_21 = mpf('0.11402777827746136984')  # my D 3.0109375 run, 21 nodes
print('lam', res['lam'][:24], 'gamma', res['gamma'][:24], 'residual %.3e' % res['residual'], 'steps', res['steps'])
print('iteration seconds', secs, 'mean %.1f' % (sum(secs) / len(secs)), 'evals', [r['evals'] for r in st])
print('corrections', ['%.3e' % r['corr'] for r in st])
print('factor %.1f s, ratio to 38,000: %.3f, per step %.2f s (2431 steps) against %.2f s (5239 steps)' % (fac['sec'], fac['sec'] / 38000, fac['sec'] / 2431, 38000 / 5239))
print('pivots %.3e .. %.3e' % (fac['pmin'], fac['pmax']))
print('newton', nw)
print('newton s/step %.3f %.3f; mm5 same plan ratios %.3f %.3f' % (int(nw[0][4]) / 2431, int(nw[1][4]) / 2431, int(nw[0][4]) / 1998, int(nw[1][4]) / 1942))
print('factor against mm5 15,685 s: %.3f; mm5 factor times newton-1 ratio: %.0f s' % (fac['sec'] / 15685, 15685 * int(nw[0][4]) / 1998))
fstamp = int(re.search(r'\[\s*(\d+) s\] M\(sigma\)', log).group(1))  # log stamps count from the run start
print('residual check %.1f s (result stamp %.1f, factor stamp %d, iterations %.1f)' % (res['sec'] - fstamp - sum(secs), res['sec'], fstamp, sum(secs)))
print('wall %.2f s (%.2f h), cores %.2f, rss %.3f GB' % (real, real / 3600, (user + sysc) / real, rss / 1e9))
print('compare lam_before', cmp_['lam_before'][:24], 'lam_after', cmp_['lam_after'][:24], 'dlam %.3e dgamma %.3e steps %d' % (cmp_['dlam'], cmp_['dgamma'], cmp_['steps']))
print('lam - mm5 lam at 3.01090625 (two steps of 3.125e-5): %s, per step %s' % (mp.nstr(lam - lam_mm5, 8), mp.nstr((lam - lam_mm5) / 2, 6)))
print('gamma - mm5 gamma (22 nodes, 3.01090625): %s; mm5 gamma - my 21-node gamma at 3.0109375: %s' % (mp.nstr(gam - gam_mm5, 8), mp.nstr(gam_mm5 - gam_21, 8)))
print('lam - sigma 8.7838: %s' % mp.nstr(lam - mpf('8.7838'), 6))
