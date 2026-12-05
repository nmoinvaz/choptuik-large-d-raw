"""Per table: how far float(D) and round(float(D), 6) move the D string; collisions of float keys. Exact parse: Fraction(Decimal(s))."""
import csv, sys, os, re
from decimal import Decimal
from fractions import Fraction
DATA = sys.argv[1]
tabs = sys.argv[2:]
def rd(p):
    return list(csv.DictReader(l for l in open(p) if not l.startswith('#')))
print(f"{'table':28}{'rows':>6}{'strD':>6}{'fltD':>6}{'r6D':>6}{'exact-dbl':>10}{'>6dec':>6}{'max|fl-D|':>11}{'max|r6-D|':>11}{'max D':>9}")
for t in tabs:
    rows = rd(os.path.join(DATA, t))
    if not rows or 'D' not in rows[0]: continue
    rows = [r for r in rows if re.fullmatch(r'[0-9.]+', r['D'])]
    S = [r['D'] for r in rows]
    ex = [Fraction(Decimal(s)) for s in S]
    fl = [float(s) for s in S]
    r6 = [round(float(s), 6) for s in S]
    mfl = max((abs(Fraction(f) - e) for f, e in zip(fl, ex)), default=0)
    mr6 = max((abs(Fraction(f) - e) for f, e in zip(r6, ex)), default=0)
    n_exact = sum(Fraction(f) == e for f, e in zip(fl, ex))
    n_dec = sum(1 for s in S if '.' in s and len(s.split('.')[1].rstrip('0')) > 6)
    print(f"{t:28}{len(S):>6}{len(set(ex)):>6}{len(set(fl)):>6}{len(set(r6)):>6}{n_exact:>10}{n_dec:>6}{float(mfl):>11.2e}{float(mr6):>11.2e}{max(fl):>9.1f}")
