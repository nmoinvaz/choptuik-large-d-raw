#!/usr/bin/env python3
"""#1222: per-product jvp time of the sequential record against this task's runs, and the sequential span with its
products rescaled to C's rate (an estimate: only the products are rescaled, nothing else in the span).

    rate_check.py RAW DIR_A DIR_C DIR_C2        RAW as for check_1222.py
"""
import json
import os
import sys

raw, A, C, C2 = sys.argv[1:5]
seq_nk = os.path.join(raw, "I1098-dh170/ladder/D10000/tail_a/nk.jsonl")


def solves(path, tags):
    out = {}
    for ln in open(path):
        r = json.loads(ln)
        if r["event"] == "solve" and r["tag"] in tags:
            out[r["tag"]] = r
    return out


ks = (15, 17, 19, 21, 23)
S = solves(seq_nk, {f"h{k} outer 0 target" for k in ks})
tjac17 = next(json.loads(l)["t_jac"] for l in open(seq_nk) if '"pc_formed"' in l and json.loads(l)["tag"] == "h17 outer 0 target")
print("per-product jvp time (t_jvp / products)")
rate = {}
for k in ks:
    r = S[f"h{k} outer 0 target"]
    print(f"  sequential h{k}: {r['t_jvp'] / r['products']:.1f} s  ({r['t_jvp']:.1f} s, {r['products']} products)")
for name, d in (("A", A), ("C", C), ("C2", C2)):
    r = solves(os.path.join(d, "nk.jsonl"), {f"h{'15-23' if name == 'A' else '15'} outer 0 target"})
    r = next(iter(r.values()))
    rate[name] = r["t_jvp"] / r["products"]
    print(f"  {name}: {rate[name]:.1f} s  ({r['t_jvp']:.1f} s, {r['products']} products)")
# the h17 step's time beyond its Jacobian and the 3 products after the refresh is the failed 25-product round
h17 = S["h17 outer 0 target"]
failed = h17["s"] - tjac17 - h17["t_jvp"]
print(f"h17: step {h17['s']:.1f} s = Jacobian {tjac17:.2f} + {h17['products']} products {h17['t_jvp']:.1f} + the rest {failed:.1f} s (25 products at {failed / 25:.1f} s)")
from check_1222 import seq_record
sq = seq_record(raw)
nprod = sum(sq["products"].values()) + 25
tprod = sum(S[f"h{k} outer 0 target"]["t_jvp"] for k in ks) + failed
rest = sq["span"] - tprod
est = rest + nprod * rate["C"]
print(f"sequential span {sq['span']} s = products {tprod:.0f} s ({nprod} products) + everything else {rest:.0f} s")
print(f"with the {nprod} products at C's {rate['C']:.1f} s: {est:.0f} s; joint wall {open(os.path.join(A, 'wall.txt')).read().split()[0]} s")
