"""Independent of the hierarchy and of the Cauchy sums: a_7.. from the stored real-D shooting values alone.
r(D) = D^7 (alpha_max(D) - 2 - sum_{k<=6} a_k D^-k) with a_1..a_6 the dyadic values (exact for k <= 6 by every route),
then an exact solve of r(D_i) = sum_{j=0}^{n-1} c_j D_i^-j at n points (mpmath, 80 digits): c_0 estimates a_7."""
import json, sys, mpmath as mp
from fractions import Fraction as F
mp.mp.dps = 80
raw = sys.argv[1]
vals = {}
for f, bits in (('sweep130/sweep_D.jsonl', 130), ('sweep210/sweep_D.jsonl', 210)):
    for l in open(f'{raw}/{f}'):
        r = json.loads(l); D = F(r['D'])
        if D >= 100 and (D not in vals or bits > vals[D][1]):
            vals[D] = (r['alpha_max'], bits)
a = {1: F(1, 2), 2: F(11, 16), 3: F(-1, 4), 4: F(-3889, 1024), 5: F(18575, 4096), 6: F(2639131, 32768)}
Ds = sorted(vals, reverse=True)
print('points:', ' '.join(f'{int(D)}@{vals[D][1]}' for D in Ds))
M = lambda D: mp.mpf(D.numerator)/D.denominator
r = {D: M(D)**7 * (mp.mpf(vals[D][0]) - 2 - sum(mp.mpf(c.numerator)/c.denominator / M(D)**k for k, c in a.items())) for D in Ds}
exact7 = mp.mpf(-52266163)/2**18
lat = [mp.mpf(-26133081)/2**17, mp.mpf(-26133082)/2**17]
for n in range(4, min(len(Ds), 11) + 1):
    for pick in ('largest', 'spread'):
        P = Ds[:n] if pick == 'largest' else [Ds[round(i*(len(Ds)-1)/(n-1))] for i in range(n)]
        A = mp.matrix([[M(D)**-j for j in range(n)] for D in P]); b = mp.matrix([r[D] for D in P])
        c = mp.lu_solve(A, b)
        print(f'n {n:2d} {pick:7s}: a_7 = {mp.nstr(c[0], 15):>22s}  - rational {mp.nstr(c[0]-exact7, 3):>10s}  '
              f'- nearest 2^-17 points {mp.nstr(c[0]-lat[0], 3):>10s} {mp.nstr(c[0]-lat[1], 3):>10s}   a_8 {mp.nstr(c[1], 10)}')
