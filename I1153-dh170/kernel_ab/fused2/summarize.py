#!/usr/bin/env python3
"""Medians (min-max) per build of the block calls' wall, the dense calls' Jacobian and factorization entries, the
ratios of the medians between builds, and the ratios per interleaved pair of runs (the first run of a build against
the first run of the next, in file-number order).
usage: python3 summarize.py [--ratios=Y/X,Z/Y] time_<n>_<B>.log ...   (builds pooled by the letter in the name)"""
import re, sys, statistics as st
args = [a for a in sys.argv[1:] if not a.startswith("--ratios=")]
ratios = [a[9:].split(",") for a in sys.argv[1:] if a.startswith("--ratios=")]
ratios = [r.split("/") for r in (ratios[0] if ratios else [])]
runs = {}
for f in sorted(args, key=lambda f: int(re.search(r"time_(\d+)_", f).group(1))):
    n, b = re.search(r"time_(\d+)_([A-Z][0-9]?)\.log", f).groups()
    r = runs.setdefault((int(n), b), {"block_wall": [], "dense_jac": [], "dense_lu": []})
    for l in open(f):
        m = re.match(r"\s+rep \d+ (block|dense): wall\s+([\d.]+) s.*entries \([^)]*\) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", l)
        if not m: continue
        if m[1] == "block": r["block_wall"].append(float(m[2]))
        else: r["dense_jac"].append(float(m[4])); r["dense_lu"].append(float(m[5]))
d = {}
for (n, b), r in runs.items():
    for k, v in r.items(): d.setdefault(b, {}).setdefault(k, []).extend(v)
print("build  n  quantity      median   min     max")
for b in sorted(d):
    for k, v in d[b].items():
        print(f"{b}  {len(v):2d}  {k:11s} {st.median(v):7.4f} {min(v):7.4f} {max(v):7.4f}")
for a, b in ratios:
    for k in d[a]:
        print(f"{a}/{b} {k}: {st.median(d[a][k]) / st.median(d[b][k]):.4f}")
    # per pair: run i of a against run i of b, by order of appearance
    ra = sorted(n for (n, x) in runs if x == a); rb = sorted(n for (n, x) in runs if x == b)
    for na, nb in zip(ra, rb):
        w = [st.median(runs[(na, a)]["block_wall"]) / st.median(runs[(nb, b)]["block_wall"])]
        j = [st.median(runs[(na, a)]["dense_jac"]) / st.median(runs[(nb, b)]["dense_jac"])]
        print(f"  pair {a}{na}/{b}{nb}: block wall {w[0]:.4f}, dense Jacobian {j[0]:.4f}")
