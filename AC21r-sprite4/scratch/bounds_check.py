"""Compare the code's bound values (probe output, point build at r_c) with my true values: bound >= true must hold. Exit 1 if any fails."""
import sys, json
import mpmath as mp
mp.mp.dps = 40
T = json.load(open('REVIEW_OUT/runs/true_values_rc.json'))
C = json.load(open(sys.argv[1]))
tol = mp.mpf(10)**-9           # the code's centre-point balls carry ~1e-12 relative radius; mine are exact: allow 1e-9 rounding
bad = []
names = {'n1':'n1','n2':'n2','JN':'JN','Mtail':'M','Enorm':'E','Lth':'L','delta':'delta'}
for side, key in (('s','s'),('0','p0')):
    for cn, tn in names.items():
        c = mp.mpf(C[side]['JN'] if cn == 'JN' else C[side]['bounds'][cn]); t = mp.mpf(T[key][tn])
        ok = c >= t*(1 - tol)
        print(f"  {side:>2s} {cn:6s} code {mp.nstr(c,10):>14s} true {mp.nstr(t,10):>14s} ratio {mp.nstr(c/t,8):>10s} {'ok' if ok else 'BOUND BELOW TRUE'}")
        if not ok: bad.append((side, cn))
eps = [abs(mp.mpf(x)) for x in T['eps']]
for i in range(2):
    b = mp.mpf(C['B'][i])
    ok = b >= eps[i]
    print(f"  B{i+1}: code {mp.nstr(b,6)} |eps_true| {mp.nstr(eps[i],6)} ratio {mp.nstr(b/eps[i],6)} {'ok' if ok else 'B BELOW |eps|'}")
    if not ok: bad.append(('B', i+1))
print("bounds below the truth:", bad)
sys.exit(1 if bad else 0)
