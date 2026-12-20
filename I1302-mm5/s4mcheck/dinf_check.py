#!/usr/bin/env python3
"""#1302 stage 4, bar C (README.md here): seed_score.py's Delta_inf estimate on the re-noded layout must lie within 5e-11
of stage 3's at W102 on the old layout (2.026831771124191297324418, F762), since both layouts converge to one Delta as M'
grows. dinf_check.py VERDICT.txt [--mutate]: --mutate moves stage 3's value by 1e-10 and must exit 1."""
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 50
old = Decimal("2.026831771124191297324418")
if "--mutate" in sys.argv[2:]:
    old += Decimal("1e-10")
m = re.search(r"Delta_inf ([0-9.]+)", open(sys.argv[1]).read())
if not m:
    print("FAIL C: no Delta_inf line in the verdict")
    sys.exit(1)
d = Decimal(m.group(1)) - old
ok = abs(d) <= Decimal("5e-11")
print(f"{'ok  ' if ok else 'FAIL'} C: Delta_inf(new layout) - Delta_inf(old) {d:.3e} (bar 5e-11)")
sys.exit(0 if ok else 1)
