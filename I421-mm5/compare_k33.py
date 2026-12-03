#!/usr/bin/env python3
"""compare_k33.py NEW.json STORED.json [--mutate]: #421's last criterion. Pass (written before the run): every entry of
sigma, sigma_str, sigma_rad, sigma_err and f in NEW equals STORED's exactly (JSON values, so floats bit for bit). Exit 0
on pass, 1 on any difference, printing the first. --mutate changes one digit of STORED's sigma_err[3] first, the control
that must exit 1."""
import json
import sys

KEYS = ("sigma", "sigma_str", "sigma_rad", "sigma_err", "f")
new, old = (json.load(open(p)) for p in sys.argv[1:3])
if "--mutate" in sys.argv:
    s = repr(old["sigma_err"][3])
    i = next(k for k, c in enumerate(s) if c in "123456789")
    old["sigma_err"][3] = float(s[:i] + str(int(s[i]) % 9 + 1) + s[i + 1:])
n = 0
for k in KEYS:
    a, b = new.get(k), old.get(k)
    if a != b:
        if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
            j = next(j for j in range(len(a)) if a[j] != b[j])
            print(f"DIFFERS {k}[{j}]: new {a[j]!r} stored {b[j]!r}")
        else:
            print(f"DIFFERS {k}: new {str(a)[:120]} stored {str(b)[:120]}")
        sys.exit(1)
    n += len(a) if isinstance(a, (list, dict)) else 1
print(f"PASS: {n} entries of {', '.join(KEYS)} equal bit for bit")
