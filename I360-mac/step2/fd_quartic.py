"""diagnose finite differences: quartic through s = -2..2 (s in units of delta) of each entry of Dgt along x_k"""
import json, glob, sys
sys.path.insert(0, '.')
from flint import arb, arb_mat, ctx
import certify_M as CM, certify_M2_fd as CFD
ctx.prec = CM.KPREC
M = 7; m = 8
pref = sys.argv[1]
ks = [int(x) for x in sys.argv[2].split(',')]
cen = json.load(open('data/M7_zero_mp_check.json'))
Cm = [[arb(x) for x in r] for r in cen['C']]
T = CM.T_matrix(Cm, M)
D1 = CFD.centre_D1('data/M7_zero_mp_check.json', T, M)
ctx.prec = CM.KPREC
Tm = arb_mat(T)
pts = {}
for f in glob.glob(pref + '*.json'):
    d = json.load(open(f))
    Dg = arb_mat([[arb(arb(x).mid()) for x in r] for r in d['Dg']])
    pts[(d['k'], d['s'])] = (d['delta'], Dg * Tm)
for k in ks:
    if not all((k, s) in pts for s in (-2, -1, 1, 2)): continue
    f = {s: pts[(k, s)][1] for s in (-2, -1, 1, 2)}; f[0] = D1
    best = []
    for i in range(m):
        for j in range(m):
            v = {s: f[s][i, j] for s in f}
            a1 = (8 * (v[1] - v[-1]) - (v[2] - v[-2])) / 12
            a2 = (16 * (v[1] + v[-1]) - (v[2] + v[-2]) - 30 * v[0]) / 24
            a3 = ((v[2] - v[-2]) - 2 * (v[1] - v[-1])) / 12
            a4 = ((v[2] + v[-2]) - 4 * (v[1] + v[-1]) + 6 * v[0]) / 24
            c = [float(x.mid()) for x in (v[0], a1, a2, a3, a4)]
            best.append((abs(c[3]) if '--by=a3' in sys.argv else abs(c[3]) / (abs(c[1]) + 1e-300), i, j, c))
    best.sort(reverse=True)
    amax = max(abs(b[3][1]) for b in best)
    print(f'k = {k}, delta {pts[(k, 1)][0]}: max |a1| {amax:.3e}; worst entries by ' + ('|a3|' if '--by=a3' in sys.argv else '|a3/a1|'))
    for r, i, j, c in best[:5]:
        print(f'   ({i},{j}) a0 {c[0]:+.3e} a1 {c[1]:+.3e} a2 {c[2]:+.3e} a3 {c[3]:+.3e} a4 {c[4]:+.3e}  '
              f'|a2/a1| {abs(c[2]/c[1]):.1e} |a3/a1| {r:.1e}')
