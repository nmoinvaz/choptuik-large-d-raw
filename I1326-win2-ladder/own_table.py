"""BASE.json with the quotients 7, 9, 11 that a state was solved with free replaced by the state's own: BASE.json STATE OUT.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o
t = json.load(open(sys.argv[1]))
z, m = load_o(sys.argv[2])
M = int(m["M"])
th, p = np.pi * np.arange(M) / M, sum(np.asarray(q) for q in z[::-1])[:M]
c = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 12, 2)}
r = {n: c[n] / c[n - 2] for n in range(3, 12, 2)}
for j in (7, 9, 11):
    if j <= int(m["kfreeze"]):
        v, old = r[j] / r[j - 2], complex(*t["quotients"][str(j)])
        t["quotients"][str(j)] = [v.real, v.imag]
        print(f"q{j} {v.real:.5f}{v.imag:+.5f}i, was {old.real:.5f}{old.imag:+.5f}i, moved {abs(v - old):.1e}")
json.dump(t, open(sys.argv[3], "w"))
