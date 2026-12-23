"""the M = 7 row's JSON from an m7_zero_mp.py run record.  usage: m7_row.py rec.json out.json SOURCE"""
import json
import sys
from math import hypot

d = json.load(open(sys.argv[1]))
p = d["zero"]
json.dump({"A": p[0], "w": p[1], "p": p, "method": f"m7_zero_mp.py Newton, radius {d['path'][2]}, iteration {d['zero_it']}",
           "source": sys.argv[3]}, open(sys.argv[2], "w"), indent=1)
x = [float(v) for v in p]
F = [x[0]] + [hypot(x[k], x[k + 1]) for k in (2, 4, 6)]
print("A %.10f w %.10f F3/F1 %.4f F5/F3 %.4f F7/F5 %.4f" % (x[0], x[1], F[1] / F[0], F[2] / F[1], F[3] / F[2]))
s35 = hypot(3.447305765 - 3.526473057, 0.230840436 - 0.211497981)
s57 = hypot(x[0] - 3.447305765, x[1] - 0.230840436)
print("shift 5-7 %.4f (3-5 %.4f, quotient %.2f); dA %+.4f dw %+.4f" % (s57, s35, s57 / s35, x[0] - 3.447305765, x[1] - 0.230840436))
