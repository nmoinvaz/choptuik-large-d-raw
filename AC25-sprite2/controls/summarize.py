import json, sys
import mpmath as mp
mp.mp.dps = 90
ok = True
for run, dps in (('run60/all60.jsonl', 60), ('run80/all80.jsonl', 80)):
    recs = [json.loads(l) for l in open('/home/sprite/outac25/' + run)]
    f0 = [r for r in recs if r['label'] == 'f0']; f1 = [r for r in recs if r['label'] == 'f1']
    tol = mp.mpf(10)**(-(dps//2))
    mx = lambda rs, k: max(mp.mpf(r[k]) for r in rs if k in r)
    print(run, ': %d f0 records, control_f0 true in %d; %d f1 records, control_gauge true in %d' %
          (len(f0), sum(r['control_f0'] for r in f0), len(f1), sum(r['control_gauge'] for r in f1)))
    print('   planted f0: max |a-exact| %s, max |b-exact| %s (d = 5 only: |c-exact| %s, |g2-exact| %s); pass level %s' % (
        mp.nstr(max(mp.mpf(r['|a-exact|']) for r in f0), 3), mp.nstr(max(mp.mpf(r['|b-exact|']) for r in f0), 3),
        mp.nstr(max(mp.mpf(r['|c-exact|']) for r in f0 if '|c-exact|' in r), 3), mp.nstr(max(mp.mpf(r['|g2-exact|']) for r in f0 if '|g2-exact|' in r), 3), mp.nstr(tol, 2)))
    print('   gauge lam = 1, left solution vs r f\'/f\'(0): max over f0 %s, over f1 %s; W(1) (d != 5): max f0 %s, f1 %s' % (
        mp.nstr(mx(f0, 'gauge_left'), 3), mp.nstr(mx(f1, 'gauge_left'), 3), mp.nstr(mx(f0, 'W(1)'), 3), mp.nstr(mx(f1, 'W(1)'), 3)))
    print('   profile mismatch at a second matching point (r = 0.6): max f1 %s; d = 5 solvability residual max %s' % (
        mp.nstr(mx(f1, 'mismatch_rm0.6'), 3), mp.nstr(max(mp.mpf(r['solvability']) for r in recs if 'solvability' in r), 3)))
    print('   Im lambda_1 max %s' % mp.nstr(mx(f1, 'lambda1_im'), 3))
    ok &= all(r['control_f0'] for r in f0) and all(r['control_gauge'] for r in f1)
    ok &= all(not r['label'] == 'error' for r in recs)
sys.exit(0 if ok else 1)
