"""#1129 scratch: the probe's band (probe_ks.py log, p rows, orders past A_0's ks) per bin of orders, as a fraction of
its total, against a band with A_1 = b_0 alone: E_N b_0 has (1 + a)^N b_0 C(N + j - 1, j) t^(N + j) at order N + j,
so at t_l the bin's fraction of the total is sum C(N + j - 1, j) t_l^j (1 - t_l)^N (a negative binomial in j, mean
N t_l/(1 - t_l), sd sqrt(N t_l)/(1 - t_l)). A_1's higher coefficients show as the difference.
Usage: band_bins.py PROBE.log N x_l a"""
import re
import sys

import mpmath as mp

mp.mp.dps = 40
log, N, xl, a = sys.argv[1], int(sys.argv[2]), mp.mpf(sys.argv[3]), mp.mpf(sys.argv[4])
z = xl**2
t = (1 - z) / (1 + a * z)
EN = ((1 + a) * t / (1 - t)) ** N
print(f"N {N}, x_l {xl}, a {a}: t_l {mp.nstr(t, 8)}, E_N(t_l) {mp.nstr(EN, 6)}, band mean order "
      f"{mp.nstr(N + N * t / (1 - t), 6)}, sd {mp.nstr(mp.sqrt(N * t) / (1 - t), 4)}")
bins, total, prev = [], None, None
for ln in open(log):
    m = re.match(r"K (\d+) \(\d+ s\):\s+p: orders>(\d+) ([0-9.e+-]+) d ([0-9.e+-]+); >\d+ ([0-9.e+-]+)", ln)
    if m:
        k1, k0, step, tot = int(m.group(1)), int(m.group(2)), float(m.group(3)), float(m.group(5))
        bins.append((k0, k1, step))
        total = tot
print(f"total past A_0 (p rows, the last K): {total:.4e}")


def frac(k0, k1):
    s = mp.mpf(0)
    for k in range(max(k0 + 1, N), k1 + 1):
        j = k - N
        s += mp.binomial(N + j - 1, j) * t**j
    return s * (1 - t) ** N


print("orders      measured    E_N b_0    ratio")
for k0, k1, step in bins:
    f = frac(k0, k1)
    r = float(step / total / f) if f > 0 else float("nan")
    print(f"{k0 + 1:5d}-{k1:<5d} {step / total:.3e}  {float(f):.3e}  {r:.3f}")
print(f"total / E_N(t_l): {total / float(EN):.4e} (the band at x^2 = 1/2, where E_N = 1, if A_1 were b_0 alone: "
      f"an estimate from this shape, not a measurement)")
