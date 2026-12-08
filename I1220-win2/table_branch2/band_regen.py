"""Re-run the ladder band's predict.py runs (the partition of the committed band: band_C2, h1414, h2828, h5657, s13, b9, c7,
d216_246 of I1177-win2/step3) on RECORDS and write OUT/<name>.{csv,json,log}. Then ladder_band.py is run by the caller.
    python band_regen.py HP RAWSTEP3 RECORDS OUT
"""
import csv, os, subprocess, sys
hp, step3, records, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
parts = [  # name, csv of the committed run, extra flags
    ('band_C2', 'band_branch_logs/band_C2.csv', []),
    ('h1414', 'item4/h1414.csv', ['--shift_record=1291']),
    ('h2828', 'item4/h2828.csv', ['--shift_record=2828']),
    ('h5657', 'item4/h5657.csv', ['--shift_record=5555']),
    ('s13', 'item4/s13.csv', []),
    ('b9', 'item5/b9.csv', []),
    ('c7', 'item6/c7.csv', []),
    ('d216_246', 'item8/d216_246.csv', ['--shift_record=250']),
]
env = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
res = []
for name, f, extra in parts:
    ts = [r['D_str'] for r in csv.DictReader(open(os.path.join(step3, f), encoding='utf8'))]
    cmd = [sys.executable, '-B', os.path.join(hp, 'i1087', 'predict.py'), records, '--targets=' + ','.join(ts), '--seeds=40',
           '--out=' + os.path.join(out, name)] + extra
    with open(os.path.join(out, name + '.log'), 'w', encoding='utf8') as lg:
        r = subprocess.run(cmd, cwd=hp, env=env, stdout=lg, stderr=subprocess.STDOUT)
    res.append((name, len(ts), r.returncode))
    print(name, len(ts), 'rc', r.returncode, flush=True)
with open(os.path.join(out, 'rc.txt'), 'w') as f:
    for x in res:
        f.write('%s %d rc %d\n' % x)
