"""sign changes and dips of a rtshoot --scan log: python3 scan_an.py LOG DELTA"""
import math, re, sys
d = float(sys.argv[2]); k = d / (4 * math.pi)
rows = [(float(m[1]), float(m[2]), m[3]) for m in re.finditer(r"scan (\S+) ln\|det\| (\S+) sign ([+-])", open(sys.argv[1]).read())]
for (r0, l0, s0), (r1, l1, s1) in zip(rows, rows[1:]):
    if s0 != s1:
        print(f"sign change lambda {r0/k:.4f} .. {r1/k:.4f} (rate {r0:.5f} .. {r1:.5f})")
ls = [x[1] for x in rows]
for i in range(1, len(rows) - 1):
    if ls[i] < ls[i-1] and ls[i] < ls[i+1] and min(ls[i-1], ls[i+1]) - ls[i] > 0.5:
        print(f"dip at lambda {rows[i][0]/k:.3f}: ln|det| {ls[i]:.2f}, neighbors {ls[i-1]:.2f} {ls[i+1]:.2f}")
print(len(rows), "values;", tail := open(sys.argv[1]).read().strip().splitlines()[-2][:100])
