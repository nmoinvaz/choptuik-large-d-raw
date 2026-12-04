import math, sys
import numpy as np
import types
src = open("/home/nathan/Source/choptuik-large-d-raw-1169w/I1169-dh170/bump/jetsize/jet_size.py").read().split("def main():")[0]
J = types.ModuleType("J"); exec(src, J.__dict__)
new = np.load(sys.argv[1]); old = np.load(sys.argv[2]); od = np.load(sys.argv[3])
for n in (8, 20):
    if f"od_48_{n}" not in od.files: continue
    o = J.exact(od[f"od_48_{n}"]); a = J.exact(new[f"qd_48_{n}"]); b = J.exact(old[f"qd_48_{n}"])
    s = J.scale(o)
    l2 = lambda x: (math.log2(x) if isinstance(x, float) else (x.bit_length() - 1 + math.log2(x / 2**(x.bit_length() - 1)))) if x else -math.inf
    print(f"M 48 nout {n}: per order, log2 s_k, log2 of the largest |x - od| / s_k (bar -200), and the entry count > 2^-200 s_k")
    for k in range(n):
        row = []
        for q in (a, b):
            e = [abs(x - y) for x, y in zip(q[k], o[k])]
            row.append((l2(max(e) / s[k]) if s[k] else 0, sum(1 for v in e if v * 2**200 > s[k])))
        # exact ratio from ints: scale cancels
        print(f"  k {k:2d} log2 s_k {l2(s[k]) - J.S:8.1f}   6.8.0 {row[0][0]:8.1f} ({row[0][1]:5d} over)   6.4.0 {row[1][0]:8.1f} ({row[1][1]:5d} over)")
