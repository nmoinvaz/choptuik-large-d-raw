#!/usr/bin/env python3
"""Addendum A: planted identification and the model-C cell words with the rows below D_cut removed.  trunc_table.py R7_DIR"""
import json, os, sys
d = sys.argv[1]
cuts = sorted((x for x in os.listdir(d) if x[0] == "3" and os.path.isdir(f"{d}/{x}")), key=float, reverse=True)
print("| D_cut | rows | n (0.05) | window 0.05 ident F/P/Q | window 0.1 ident F/P/Q | cell C 0.05 word (LOO fin / pow) | cell C 0.1 word | F Delta(3) / L Delta(3), C 0.05 | all >= 90 % at 0.05 |")
print("|---|---|---|---|---|---|---|---|---|")
res = {}
for dc in cuts:
    p5 = json.load(open(f"{d}/{dc}/planted_0.05_C.json")); p1 = json.load(open(f"{d}/{dc}/planted_0.1_C.json")); r = json.load(open(f"{d}/{dc}/real_C.json"))
    rows = sum(1 for _ in open(f"{d}/tables/trunc_{dc}.csv")) - 1
    i5 = {t: p5["confusion"][t]["rate"] for t in "FPQ"}; i1 = {t: p1["confusion"][t]["rate"] for t in "FPQ"}
    c5, c1 = r["0.05"], r["0.1"]
    ok = all(v >= 0.9 for v in i5.values())
    res[dc] = ok
    print(f"| {dc} | {rows} | {p5['n']} | {i5['F']:.2f}/{i5['P']:.2f}/{i5['Q']:.2f} | {i1['F']:.2f}/{i1['P']:.2f}/{i1['Q']:.2f} | {c5['verdict']} ({c5['score_finite']:.3g} / {c5['score_power']:.3g}) | {c1['verdict']} ({c1['score_finite']:.3g} / {c1['score_power']:.3g}) | {c5['pred']['F']['3.0']:.4f} / {c5['pred']['L']['3.0']:.4f} | {'yes' if ok else 'no'} |")
# decisive D_cut: the largest cut such that it and every smaller cut pass
dec = None
for dc in sorted(cuts, key=float):   # from the smallest cut up
    if all(res[x] for x in cuts if float(x) <= float(dc)):
        dec = dc
print(f"\nT2: largest D_cut such that every cut at or below it has identification >= 90 % for F, P and Q at window 0.05: {dec}")
