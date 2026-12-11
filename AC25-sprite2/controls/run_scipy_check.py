"""independent double-precision shooting (scipy DOP853) against the 80-digit series values; starts perturbed by 0.1%/2%/0.05"""
import json, glob, subprocess, sys
import mpmath as mp
mp.mp.dps = 40
R = {}
for f in glob.glob('/home/sprite/outac25/run80/w80_*.jsonl'):
    for l in open(f):
        r = json.loads(l)
        if r.get('label') == 'f1': R[r['d']] = r
ok = True
print('%-7s %-14s %-14s %-12s %-12s %-12s %s' % ('d', 'lam_1 series', 'lam_1 scipy', '|dlam|', '|da|/a', '|db|', 'mutated lam_1 (must move)'))
for d in sys.argv[1:]:
    key = str(mp.nstr(mp.mpf(d), 8)) if '.' in d else d + '.0'
    r = R[key]
    a, b, lam = float(r['a']), float(r['b']), float(r['lambda1'])
    cmd = ['python', '/home/sprite/wac25/solver/harmony/magnetism/wavemap_ode_check.py', d, repr(a*1.001), repr(b*0.98 if abs(b) > 1e-3 else b + 1e-3), repr(lam + 0.05)]
    out = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
    mut = json.loads(subprocess.run(cmd + ['--mutate=coef'], capture_output=True, text=True, check=True).stdout)
    dl = abs(out['lambda1'] - lam)
    print('%-7s %-14.10f %-14.10f %-12.2e %-12.2e %-12.2e %.6f' % (d, lam, out['lambda1'], dl, abs(out['a'] - a)/a, abs(out['b'] - b), mut['lambda1']))
    ok &= dl < 1e-6 and abs(mut['lambda1'] - lam) > 1e-4
sys.exit(0 if ok else 1)
