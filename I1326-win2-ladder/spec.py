"""harmonics of two states, block by block: the largest change of a shared harmonic, and the top harmonics of each: A B"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o


def blocks(path):
    z, m = load_o(path)
    M, K = int(m["M"]), len(m["nodes"])
    z = sum(np.asarray(q) for q in z[::-1])
    names = ["p1", "c0"] + [f"{f}{x:g}" for x in m["nodes"] for f in "pmc"] + ["mh"]
    odd = [True, False] + [f in "pm" for x in m["nodes"] for f in "pmc"] + [True]
    th = np.pi * np.arange(M) / M
    out = {}
    for i, (name, o) in enumerate(zip(names, odd)):
        v = z[i * M:(i + 1) * M]
        out[name] = {n: (2.0 / M if n else 1.0 / M) * complex(v @ np.cos(n * th), v @ np.sin(n * th)) for n in range(1 if o else 0, M, 2)}
    return out, M, float(z[-1])


(a, Ma, da), (b, Mb, db) = blocks(sys.argv[1]), blocks(sys.argv[2])
print(f"Delta {da:.10f} (M {Ma}) {db:.10f} (M {Mb}), change {db - da:+.3e}")
r = lambda s, n: s["p1"][n] / s["p1"][n - 2]
print("p1 ratios r_n of A, and |change| over |r_n|: " + " ".join(f"{n}:{abs(r(a, n)):.4f}/{abs(r(b, n) / r(a, n) - 1):.0e}" for n in range(3, 24, 2)))
print("p1 harmonic over harmonic 1, A: " + " ".join(f"{n}:{abs(a['p1'][n] / a['p1'][1]):.1e}" for n in (13, 23, 25, 27, 29, 31)))
print("p1 harmonic over harmonic 1, B: " + " ".join(f"{n}:{abs(b['p1'][n] / b['p1'][1]):.1e}" for n in (13, 23, 25, 31, 39, 47) if n in b["p1"]))
print("block: its largest harmonic | largest change of a shared harmonic over it (at n) | top two harmonics over it, A / B")
for name in a:
    big = max(abs(v) for v in a[name].values())
    d, n = max((abs(a[name][n] - b[name][n]) / big, n) for n in a[name] if n in b[name])
    top = lambda s: max(abs(s[name][k]) for k in sorted(s[name])[-2:]) / big
    print(f"  {name:6s} {big:.2e} | {d:.1e} (n {n}) | {top(a):.1e} / {top(b):.1e}")
