"""shares.py DIR: the tables of the whole solves and their parts (CRATE_SURVEY.md 4.4), from old.log, new.log, product4.log"""
import re, sys
def read(f):
    t = open(f).read(); g = lambda p: sum(map(float, re.findall(p, t)))
    a, u = map(float, re.search(r"([\d.]+) real\s+([\d.]+) user", t).groups())
    v = [g(r"orthonormal .*: ([\d.]+) s"), float(re.search(r"jacobian 0: .*the factors at (\d+) s", t)[1]) + g(r"factors ([\d.]+) s, sub"), g(r"small matrix ([\d.]+) s")]
    return v + [a - sum(v), a, u]
old, new, prod = (read(f"{sys.argv[1]}/{n}.log") for n in ("old", "new", "product4"))
names = "Gram-Schmidt", "Jacobians and factors", "small matrix", "the rest", "whole solve", "user time"
for i, n in enumerate(names):
    cells = [f"{r[i]:8.1f} s {100 * r[i] / r[4]:3.0f} %" if i < 4 else f"{r[i]:8.1f} s {100 * (r[i] / old[i] - 1):+6.1f} %" for r in (old, new, prod)]
    print(f"{n:22s}", " | ".join(cells))
print("of the whole solve before: " + ", ".join(f"{n} {100 * (b[i] - a[i]) / old[4]:+.1f} %" for n, i, a, b in (("Gram-Schmidt", 0, old, new), ("point loop", 1, old, new), ("products", 4, new, prod))))
