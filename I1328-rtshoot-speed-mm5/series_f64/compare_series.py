"""compare_series.py DIR: the largest difference of any number in the final states of the pairs f64 = 0 and f64 = 1"""
import sys
from fractions import Fraction
for c in ("s4_D", "s4_M", "s6_J"):
    a, b = (open(f"{sys.argv[1]}/{c}_f{k}.txt").read().split() for k in (0, 1))
    assert len(a) == len(b)
    d = [abs(float(Fraction(x) - Fraction(y))) for x, y in zip(a, b) if x != y]
    print(f"{c}: {len(a)} numbers, {len(d)} differ, by at most {max(d, default=0.0):.1e}")
