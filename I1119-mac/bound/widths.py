#!/usr/bin/env python3
"""Widest digit width per FFT length: proved (B below a threshold) and measured (worst pattern below a threshold)."""
import collections, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from fft_bound import bound, MU, digits

mx, bad, tt = collections.defaultdict(float), collections.defaultdict(int), {}
for ln in open(sys.argv[1]):
    f = ln.split()
    if len(f) < 14 or f[0] != "m":
        continue
    k = (f[9], int(f[1]), int(f[5]))
    mx[k] = max(mx[k], float(f[13])); bad[k] += int(f[-1]); tt[k] = int(f[7])

def proved(tw, m, thr):
    for b in range(16, 7, -1):
        t = tt.get((tw, m, b)) or digits(b)
        if bound(m, b, t, MU[tw]) < thr:
            return b
    return None

def measured(tw, m, thr):
    for b in range(16, 9, -1):
        k = (tw, m, b)
        if k in mx and mx[k] < thr and not bad[k]:
            return b
    return None

print("widest digit width (bits) per FFT length 2^m, prec 424, spread 128")
print("            proved B<1/4      proved B<3/4      measured <1/8     measured <1/4")
print("  m         libm  dd          libm  dd          libm  dd          libm  dd")
for m in range(12, 18):
    r = [proved("libm", m, .25), proved("dd", m, .25), proved("libm", m, .75), proved("dd", m, .75),
         measured("libm", m, .125), measured("dd", m, .125), measured("libm", m, .25), measured("dd", m, .25)]
    print(f"  {m:<9} " + "      ".join(f"{x!s:<4} {y!s:<4}" for x, y in zip(r[::2], r[1::2])))
