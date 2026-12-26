"""largest difference of two text states: absolute over all numbers, and of omega and A"""
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80
a, b = (open(p).read().split() for p in sys.argv[1:3])
if a[:2] != b[:2] or len(a) != len(b): sys.exit(f"different M, J or length: {a[:3]} {b[:3]}, {len(a)} {len(b)}")
d = [abs(Decimal(u) - Decimal(v)) for u, v in zip(a[3:], b[3:])]
print(f"M {a[0]} J {a[1]}: omega differs {float(d[0]):.1e}, A {float(d[1]):.1e}, largest of all {len(d)} numbers {float(max(d)):.1e}")
