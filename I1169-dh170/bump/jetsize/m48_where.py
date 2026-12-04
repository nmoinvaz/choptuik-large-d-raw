import math, sys, types
import numpy as np
src = open("/home/nathan/Source/choptuik-large-d-raw-1169w/I1169-dh170/bump/jetsize/jet_size.py").read().split("def main():")[0]
J = types.ModuleType("J"); exec(src, J.__dict__)
new = np.load(sys.argv[1]); od = np.load(sys.argv[2])
n = 8
o = J.exact(od[f"od_48_{n}"]); a = J.exact(new[f"qd_48_{n}"]); s = J.scale(o)
N = len(o[0])
for k in (1, 5):
    e = [abs(x - y) / s[k] / J.U for x, y in zip(a[k], o[k])]   # in u s_k, float
    top = sorted(range(N), key=lambda i: -e[i])[:6]
    print(f"k {k}: top entries (index, err in u s_k):", [(i, round(e[i])) for i in top])
    blocks = [max(e[i:i + 224]) for i in range(0, N, 224)]
    print(f"k {k}: max err by block of 224 entries (u s_k):", [round(b) for b in blocks])
    print(f"k {k}: |o| of the top entry / s_k: {[round(float(abs(o[k][i]) / s[k]), 4) for i in top]}; median err {sorted(e)[N // 2]:.0f} u s_k")
