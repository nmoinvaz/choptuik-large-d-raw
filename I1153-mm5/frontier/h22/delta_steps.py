# Steps of Delta - Delta0 for the h22 walk, point n = 8..20 (W(n-1)), with how each start was made and the chart's margin.
# Delta - Delta0 is read from each W*/check.txt ("d" = |Delta - Delta0| to 20 digits, sign from the "Delta-Delta0" field,
# negative at every point from n = 9; W7's check.txt has only "d"). The margin is the pilot's state line of the last state
# of the run (the converged state), from run_W*.out. The chart hash is of h, h' and the plan (segs) in the converged npz.
# usage: python3 -I delta_steps.py [--mutate sign|chart]   (--mutate must make the check exit 1)
import sys, re, glob, json, hashlib, os
from decimal import Decimal, getcontext
import numpy as np
getcontext().prec = 40
H = os.path.dirname(os.path.abspath(__file__))
mut = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else ''
def hh(x): return hashlib.sha256(np.asarray(x, dtype=np.float64).tobytes()).hexdigest()[:10]
rows = []
for m in range(7, 20):
    n = m + 1
    t = open(f'{H}/W{m}/check.txt').read()
    d = Decimal(re.search(r' d (\S+)', t).group(1))
    s = re.search(r'Delta-Delta0 (\S+)', t)
    dd = -d if (s is None or float(s.group(1)) < 0) else d
    if mut == 'sign' and m == 12: dd = -dd
    log = open(f'{H}/run_W{m}.out').read()
    mg = re.findall(r'^[0-9:]+ state \d+: .*?margin ([0-9.e+-]+)', log, re.M)
    npz = [f for f in glob.glob(f'{H}/W{m}/*_M320.npz') if not f.endswith('_ckpt.npz')][0]
    me = json.loads(str(np.load(npz, allow_pickle=True)['meta']))
    hs = hh(me['h'] if not (mut == 'chart' and m == 15) else [x + 1e-18 for x in me['h']]) + '/' + hh(me['hp']) + '/' + hh([x for g in me['segs'] for x in g])
    # state 0 of a copy start is not the converged state's margin (see the table), so the last state line is the one
    rows.append((n, m, dd, float(mg[-1]), hs, 'copy' if m <= 12 else 'keep-chart build', (re.search(r' diff (\S+)', t).group(1) if ' diff ' in t else None)))
print(f"{'n':>3} {'W':>4} {'start':<17} {'D-D0 (1e-9)':>13} {'step (1e-12)':>13} {'d2 (1e-12)':>11} {'margin (1e-4)':>14} {'dmargin (1e-6)':>15}  chart h/h'/plan")
prev = pstep = pm = None
for n, m, dd, mg, hs, how, _ in rows:
    step = None if prev is None else (dd - prev) * Decimal(10) ** 12
    d2 = None if (step is None or pstep is None) else step - pstep
    dm = None if pm is None else (mg - pm) * 1e6
    f = lambda v, w, p: f"{float(v):>{w}.{p}f}" if v is not None else ' ' * (w - 1) + '-'
    print(f"{n:>3} W{m:<3} {how:<17} {float(dd) * 1e9:>13.6f} {f(step, 13, 3)} {f(d2, 11, 3)} {mg * 1e4:>14.3f} {f(dm, 15, 2)}  {hs}")
    prev, pstep, pm = dd, step, mg
hs_all = {r[4] for r in rows}
print(f"distinct charts among W7..W19: {len(hs_all)}")
bad = len(hs_all) != 1
# the table's Delta - Delta0 against the walk check's own diff column (two points back), where check.txt has one
mism = [(r[0], r[5]) for i, r in enumerate(rows) if r[6] is not None and i >= 2 and abs(float(r[2] - rows[i - 2][2]) - float(r[6])) > 1e-3 * abs(float(r[6])) + 1e-16]
print('diff column mismatches:', mism if mism else 'none')
if mut: print('mutation', mut, 'detected' if (bad or mism) else 'NOT DETECTED')
sys.exit(1 if (bad or mism) else 0)
