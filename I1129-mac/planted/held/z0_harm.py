"""#1129 held item, a diagnostic: the odd harmonics of p1 at a start point's z0 (hstep.py's transform), and the sum of
squares of the Delta components of the near-null vectors listed in a nearnull.py log (up to a sigma bar).
Usage (from planted/): held/z0_harm.py START.npz NEARNULL.log [--bar=1e-34]"""
import sys
import os
import re

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from band1_family import opt  # noqa: E402
import basin as b  # noqa: E402
import held as h  # noqa: E402
from mpmath import mp  # noqa: E402

mp.dps = 60
z0, mt, M, L, D, N, ksf = b.start(sys.argv[1])
p1 = [mp.mpf(0)] * M
for part in z0:
    for j in range(M):
        p1[j] += mp.mpf(float(part[j]))
hk = h.harm_mp(p1, M)
print(f"z0 p1 odd harmonics ({os.path.basename(sys.argv[1])}, D {mt['D_str']}): "
      + ", ".join(f"k{k} {float(abs(hk[k])):.2e}" for k in sorted(hk)), flush=True)
bar = float(opt("bar", "1e-34"))
s2, n = 0.0, 0
for ln in open(sys.argv[2]):
    m = re.match(r"v\d+: sigma ([0-9.e+-]+); Delta ([0-9.e+-]+);", ln)
    if m and float(m.group(1)) < bar:
        s2 += float(m.group(2)) ** 2
        n += 1
print(f"near-null vectors below sigma {bar:.0e} in {os.path.basename(sys.argv[2])}: {n}; "
      f"sum of Delta components squared {s2:.3e}", flush=True)
