# the exact rational a_1..a_14 summed at real D against the shooting values alpha_max(D) of notes/HARMONY.md (130 bits)
import csv, mpmath as mp
mp.mp.dps = 50
a = {}
for r in csv.DictReader(open('/home/sprite/outac22c/final/alpha_max_rational.csv')):
    n, q = r['a_k_exact'].split('/') if '/' in r['a_k_exact'] else (r['a_k_exact'], '1')
    a[int(r['k'])] = mp.mpf(int(n))/int(q)
ref = {100: '2.00506846255318559736748799497', 200: '2.00251715389175589078524201687', 300: '2.00167429582940146757742201648', 500: '2.00100274793938462032971708292'}
print('D, shooting alpha_max(D), sum_{k<=K} a_k/D^k - shooting for K = 8, 10, 12, 14, and the next term a_14 D^-14')
for D, v in ref.items():
    v = mp.mpf(v)
    out = []
    for K in (8, 10, 12, 14):
        out.append(mp.nstr(2 + sum(a[k]/mp.mpf(D)**k for k in range(1, K + 1)) - v, 3))
    print(D, v, out, mp.nstr(a[14]/mp.mpf(D)**14, 3))
