"""V0, W and state radius of box step logs at the same path positions. usage: curve.py log [log ...]"""
import math
import re
import sys

PAT = re.compile(r"(ray|arc) t ([0-9.]+) .*steps (\d+) +state radius \(box\) ([0-9.e+-]+) +V0 radius ([0-9.e+-]+) +"
                 r"W radius ([0-9.e+-]+).*\[(\d+) s\]")
MARKS = [("ray", t) for t in (0.01, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 0.95)] + [("arc", t) for t in (0.3, 0.6, 0.95)]

for path in sys.argv[1:]:
    rows = [m.groups() for m in (PAT.search(line) for line in open(path)) if m]
    print(path.rsplit("/", 1)[-1], f"(last: {rows[-1][0]} t {rows[-1][1]}, step {rows[-1][2]}, {rows[-1][6]} s)")
    for leg, t in MARKS:
        leg_rows = [(float(r[1]), r) for r in rows if r[0] == leg]
        for (t0, a), (t1, b) in zip(leg_rows, leg_rows[1:]):
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                v = [math.exp((1 - f) * math.log(float(a[i])) + f * math.log(float(b[i]))) for i in (3, 4, 5)]
                n = (1 - f) * int(a[2]) + f * int(b[2])
                print(f"   {leg} {t:4.2f}  step {n:6.0f}  state {v[0]:.2e}  V0 {v[1]:.2e}  W {v[2]:.2e}")
                break
