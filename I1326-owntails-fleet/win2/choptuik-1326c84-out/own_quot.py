"""own_quot.py STATE SOLVED TABLE.json OUT.json: the quotients of a state's own harmonics up to SOLVED, those above from TABLE"""
import json, sys
import numpy as np
f, k, tab, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
z = np.load(f, allow_pickle=True); M = int(json.loads(z["meta"].item())["M"]); p = z["zh"][:M]; th = np.pi * np.arange(M) / M
c = {n: 2.0 / M * complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
r = {n: c[n] / c[n - 2] for n in range(3, 24, 2)}
t = json.load(open(tab))["quotients"]
q = {str(n): ([(r[n] / r[n - 2]).real, (r[n] / r[n - 2]).imag] if n <= k else t[str(n)]) for n in range(7, 24, 2)}
json.dump({"quotients": q}, open(out, "w"), indent=1)
print(f, " ".join(f"{n}:{abs(complex(*q[n])):.4f}{'' if int(n) <= k else '*'}" for n in q))
