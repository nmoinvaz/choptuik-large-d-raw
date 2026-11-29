#!/usr/bin/env python3
"""Worst measured |z - c| over the sign patterns, per twiddle table, length and digit width, next to the proved bound."""
import collections, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from fft_bound import bound, MU

path = sys.argv[1]
mx, bad, cnt = collections.defaultdict(float), collections.defaultdict(int), collections.defaultdict(int)
tt = {}
for ln in open(path):
    f = ln.split()
    if len(f) < 14 or f[0] != "m":
        continue
    m, b, t, tw = int(f[1]), int(f[5]), int(f[7]), f[9]
    k = (tw, m, b)
    mx[k] = max(mx[k], float(f[13]))
    bad[k] += int(f[-1])
    cnt[k] += 1
    tt[k] = t
for tw in ("libm", "dd"):
    print(f"twiddles {tw}: worst measured max|z-c| (proved bound), misrounded values in brackets")
    print("  m   " + "".join(f"b={b:<18}" for b in range(16, 9, -1)))
    for m in range(12, 18):
        row = ""
        for b in range(16, 10 - 1, -1):
            k = (tw, m, b)
            if cnt[k] == 0:
                row += f"{'-':<20}"
                continue
            s = f"{mx[k]:.3g} ({bound(m, b, tt[k], MU[tw]):.3g})" + (f"[{bad[k]}]" if bad[k] else "")
            row += f"{s:<20}"
        print(f"  {m:<3} {row}")
