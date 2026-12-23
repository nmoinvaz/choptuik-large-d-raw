"""Delta after each harmonic of a release_ls log: python tail_summary.py rls.log"""
import re
import sys
from datetime import datetime, timedelta
from decimal import Decimal, getcontext

getcontext().prec = 50
text = open(sys.argv[1], encoding="utf-8").read()
start = Decimal(re.search(r"^release_ls from .*Delta ([0-9.]+)", text, re.M).group(1))

order, began, delta, state = [], {}, {}, {}
for line in text.splitlines():
    if m := re.match(r"\s+h(\d+) outer 0 \(.*starts (\d\d:\d\d:\d\d) UTC", line):
        k = int(m.group(1))
        order.append(k)
        began[k] = datetime.strptime(m.group(2), "%H:%M:%S")
    elif m := re.match(r"  h(\d+) outer \d+: .*lam [0-9.]+, Delta ([0-9.]+) \(", line):
        delta[int(m.group(1))] = Decimal(m.group(2))
    elif m := re.match(r"  h(\d+)\b.*: (released|harmonic \d+ not released)$", line):
        state[int(m.group(1))] = "released" if m.group(2) == "released" else "not released"

print(f"{'start':>5}  {start}")
before = start
for i, k in enumerate(order):
    after = delta.get(k, before)
    wall = ""
    if i + 1 < len(order):
        d = (began[order[i + 1]] - began[k]) % timedelta(days=1)
        wall = f"  {d.total_seconds() / 60:.1f} min"
    print(f"{'h' + str(k):>5}  {after}  change {float(after - before):+.2e}  "
          f"from start {float(after - start):+.2e}  {state.get(k, 'not finished')}{wall}")
    before = after
