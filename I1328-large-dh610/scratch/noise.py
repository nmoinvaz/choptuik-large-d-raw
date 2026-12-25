"""predictor in D^-1/2: noise amplification sum|w| per order and step, and the miss in d4(0) at a solved D: python3 noise.py LIST DTO [SOLVED]"""
import sys, re
import mpmath as mp
sys.argv, a = sys.argv[:1] + ['x'], sys.argv
import importlib.util
src = open('scratch/d4cmp.py').read().split('\n'); exec('\n'.join(src[1:src.index(next(l for l in src if l.startswith('    return')))+1]))
ps = [p for p in open(a[1]).read().split() if '_qd' in p]; D = [mp.mpf(re.search(r'_([\d.]+)_', p)[1]) for p in ps]
to = mp.mpf(a[2]); keep = [i for i in range(len(D)) if D[i] < to]
H = [rd(ps[i]) for i in keep]; D = [D[i] for i in keep]
S = rd(a[3]) if len(a) > 3 else None
for o in (4, 6, 8, 10, 12, 14, 16):
    d = D[-o:]; x = [1/mp.sqrt(v) for v in d]; X = 1/mp.sqrt(to)
    w = [mp.fprod((X-x[j])/(x[i]-x[j]) for j in range(len(x)) if j != i) for i in range(len(x))]
    p = [mp.fsum(w[i]*mp.sqrt(d[i]/to)*h[k] for i, h in enumerate(H[-o:])) for k in range(16)]
    print(o, 'sum|w| %.0e' % mp.fsum(map(abs, w)), ' '.join('%.0e' % abs(p[k]-(S[k] if S else 0)) for k in range(16)))
