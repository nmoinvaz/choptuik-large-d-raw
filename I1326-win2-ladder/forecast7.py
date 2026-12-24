"""7's Delta and A at D 74 from 3 to 6, polynomials in 1/(n + c); leave-one-out is 6 from 3, 4, 5.
M 32 rows for 3 and 4 (s3r/D74.npz, and ctl/1_D74.npz for 1, s4k9/D74.npz), M 48 for 5 (grid/m48_5_74.npz) and 6 (the march's D74.0, tied to its own
ratios to first order: states/own74/ties.json)."""
import json
delta = {1: 1.7794409975025, 3: 1.681137296392, 4: 1.6572561270094, 5: 1.6431440885483, 6: float(json.load(open("states/own74/ties.json"))["Delta_own"])}
A = {1: 2.915877, 3: 4.934584, 4: 5.702735, 5: 6.401144, 6: 7.052597}


def at(v, ns, n, c):
    x = [1 / (k + c) for k in ns]
    X = 1 / (n + c)
    total = 0.0
    for i, k in enumerate(ns):
        w = 1.0
        for j in range(len(ns)):
            if j != i:
                w *= (X - x[j]) / (x[i] - x[j])
        total += w * v[k]
    return total


for name, v in (("Delta", delta), ("A", A)):
    print(f"{name}: c, leave-one-out errors of 6 from 3,4,5 and from 1,3,4,5; 7 from 4..6, 3..6, 1 and 3..6")
    for c in (0, 0.5, 1, 1.5, 2, 3):
        print(f"  {c:4}  {at(v, [3, 4, 5], 6, c) - v[6]:+.2e}  {at(v, [1, 3, 4, 5], 6, c) - v[6]:+.2e}  {at(v, [4, 5, 6], 7, c):.7f}  {at(v, [3, 4, 5, 6], 7, c):.7f}  {at(v, [1, 3, 4, 5, 6], 7, c):.7f}")
