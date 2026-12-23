"""Numbers the report derives from the stored tables: distances to the ten-solve limit and the delta ratio."""
import csv, re
W = '/Users/nathan/Source/choptuik-1326z9/solver/inner_stokes/data/'
O = '/Users/nathan/Source/out-1326z9/'
rows = list(csv.DictReader(open(W + 'second_zero_by_M.csv')))
lim = next(r for r in rows if r['M'] == 'inf' and 'ten full solves' in r['method'])
LA, Lw = float(lim['A']), float(lim['w_over_winf'])
for M in ('7', '9'):
    r = next(r for r in rows if r['zero'] == 'second' and r['M'] == M and 'multiprecision' in r['method'])
    print(f"M {M}: A - limit {float(r['A']) - LA:+.3e}, w - limit {float(r['w_over_winf']) - Lw:+.3e}")
known = {r['M']: r for r in rows if r['zero'] == 'known' and 'multiprecision' in r['method']}
kz = {r['M']: float(r['w_over_winf']) - 1 for r in csv.DictReader(open(W + 'zeros_by_M.csv'))}
e = {M: float(next(r for r in rows if r['zero'] == 'second' and r['M'] == M and 'multiprecision' in r['method'])['w_over_winf']) - Lw for M in ('7', '9')}
print(f"known zero |w - 1| at M 9 over M 7: {abs(kz['9'] / kz['7']):.3f}; second zero: {abs(e['9'] / e['7']):.3f}")
d5 = float(re.search(r'\|r_1\| = (\S+)', open(O + 'r1_d5_r10.txt').read())[1])
d7 = float(re.search(r'\|r_1\| = (\S+)', open(O + 'r1_d7_r10.txt').read())[1])
print(f"|delta_5| {d5:.6e} |delta_7| {d7:.6e} ratio {d7 / d5:.3f}")
