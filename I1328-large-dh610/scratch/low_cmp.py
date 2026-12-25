"""own low walk against hp/data/delta_all.csv: python3 low_cmp.py LOG"""
import csv, re, sys
from decimal import Decimal as X, getcontext
sys.path.insert(0, '/home/nathan/Source/choptuik-1328d/hp')
getcontext().prec = 40
ref = {float(r['D']): (X(r['Delta']), r) for r in csv.DictReader(open('/home/nathan/Source/choptuik-1328d/hp/data/delta_all.csv'))}
seen = {}
for l in open(sys.argv[1]):
    m = re.search(r'D (\d[\d.]*).*?Delta (\d\.\d+)', l)
    if m: seen[float(m[1])] = X(m[2])
for d, v in sorted(seen.items()):
    if d in ref: print(d, v, '%.1e' % (v - ref[d][0]))
