"""Python mirror of the Lean box check for the family nu of mu = nu, in exact fractions.

Box (a, b) of grid n: s in [a/(3n), (a+1)/(3n)], u in [b/(2n), (b+1)/(2n)], a, b = 0..n; w in [W0, W1].
hiB/loB: monomial-wise bounds; check max(lo^2, hi^2) for nR and nI summed <= K prod loB(F_c), every loB(F_c) >= 0."""
import sys, time, json
from fractions import Fraction as Fr
g = json.load(open('gen_c.json'))
nR, nI = g['nR'], g['nI']
Fs = [[(1, 0, 2, 2), (4, 0, 0, 0)], [(1, 2, 2, 0), (-4, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)],
      [(1, 2, 2, 0), (4, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)], [(4, 2, 2, 0), (-8, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)],
      [(4, 2, 2, 0), (8, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)]]
W0, W1 = Fr(38221, 10000), Fr(38222, 10000)
S = Fr(11028, 10000)
K = 4*S*S
def hiB(P, b):
    s0, s1, u0, u1, w0, w1 = b
    return sum(c*(s1**a*u1**bb*w1**k) if c >= 0 else c*(s0**a*u0**bb*w0**k) for c, a, bb, k in P)
def loB(P, b):
    s0, s1, u0, u1, w0, w1 = b
    return sum(c*(s0**a*u0**bb*w0**k) if c >= 0 else c*(s1**a*u1**bb*w1**k) for c, a, bb, k in P)
def run(n, K=K):
    worst, fails = 0.0, 0
    for a in range(n + 1):
        for b in range(n + 1):
            bx = (Fr(a, 3*n), Fr(a + 1, 3*n), Fr(b, 2*n), Fr(b + 1, 2*n), W0, W1)
            r = max(loB(nR, bx)**2, hiB(nR, bx)**2)
            i = max(loB(nI, bx)**2, hiB(nI, bx)**2)
            d = [loB(F, bx) for F in Fs]
            prod = 1
            for x in d: prod *= x
            ok = all(x >= 0 for x in d) and r + i <= K*prod
            fails += not ok
            ratio = float(((r + i)/(4*prod)))**0.5 if prod > 0 else float('inf')
            worst = max(worst, ratio)
    return worst, fails
if __name__ == '__main__':
    for n in map(int, sys.argv[1:]):
        t = time.time(); wst, f = run(n)
        print(f'n={n}: boxes {(n+1)**2}, worst sqrt((r+i)/(4 prod)) = {wst:.6f} (S = 1.1028), fails {f}, {time.time()-t:.1f} s')
