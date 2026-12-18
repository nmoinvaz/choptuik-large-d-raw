"""relative difference of two charts' Gamma, entry by entry: python3 gamma_compare.py a.json b.json"""
import json, sys
from flint import arb, ctx
ctx.prec = 320
a, b = (json.load(open(f))["Gamma"] for f in sys.argv[1:3])
rel = [[float((abs(arb(x) - arb(y)) / abs(arb(y))).mid()) for x, y in zip(r, s)] for r, s in zip(a, b)]
for i, r in enumerate(rel):
    print(f"row {i}: " + " ".join(f"{v:.2e}" for v in r))
print(f"largest relative difference {max(max(r) for r in rel):.2e}")
