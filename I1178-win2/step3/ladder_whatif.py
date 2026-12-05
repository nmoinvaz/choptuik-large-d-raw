# ladder_whatif.py: the full-solve limit's bar (hp/data/ladder_fit_real.json) re-run by the same rule with the stored points changed
import sys, os, json
sys.argv = [sys.argv[0], 'real']
sys.path.insert(0, 'D:/choptuik-i1178g/hp'); os.chdir('D:/choptuik-i1178g/hp')
import mpmath as mp
import ladder_fit as LF
import csv
d = json.load(open('data/ladder_fit_real.json'))
mp.mp.dps = 60
rows = {r['D']: r for r in csv.DictReader(open('data/delta_all.csv')) if r['kind'] == 'direct'}
P = {}
for x, v in d['points'].items():
    r = rows[str(float(x))] if str(float(x)) in rows else rows[x]
    P[x] = dict(Delta=mp.fsum(mp.mpf(float(r[f'Delta_q{i}'])) for i in range(4) if r[f'Delta_q{i}'] != ''), sigma=float(r['err']))
Ds = sorted(P, key=float)
def run(label, keep=None, scale=1.0, F=d['F']):
    L = [float(x) for x in Ds if keep is None or keep(float(x))]
    ys = [LF.a(P[x]['Delta']) for x in [y for y in Ds if keep is None or keep(float(y))]]
    sig = [P[x]['sigma'] * scale for x in Ds if keep is None or keep(float(x))]
    recs = LF.real_recs(L, ys, sig)
    est = LF.select(recs, L)
    if est is None:
        print(f"{label:40s} no quote"); return
    print(f"{label:40s} n {len(L):2d}  value {recs[est['central']]['val'].mid().str(18, radius=False)}  h {est['h']:.2e}  s {est['s']:.2e}  E {F * est['E0']:.2e}  D0 {est['D0']:g}")
run('stored points (F 2.7154)')
run('every sigma x 0.5', scale=0.5)
run('every sigma x 0.25', scale=0.25)
run('D <= 4000 only (14 points)', keep=lambda D: D <= 4000)
run('D <= 2000 only (12 points)', keep=lambda D: D <= 2000)
run('D >= 300 (drop the D 250 point)', keep=lambda D: D >= 300)
run('every other point (10 points)', keep=lambda D: Ds.index(next(x for x in Ds if float(x) == D)) % 2 == 0)
