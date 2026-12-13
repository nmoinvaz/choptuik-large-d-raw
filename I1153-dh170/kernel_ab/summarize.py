#!/usr/bin/env python3
"""Medians (min-max) per build of the block calls' wall, the dense calls' Jacobian and factorization entries.
usage: python3 summarize.py time_<n>_<B>.log ...   (builds pooled by the letter in the name)"""
import re, sys, statistics as st
d = {}
for f in sys.argv[1:]:
    b = re.search(r"time_\d+_([A-Z])\.log", f).group(1)
    r = d.setdefault(b, {"block_wall": [], "dense_jac": [], "dense_lu": []})
    for l in open(f):
        m = re.match(r"\s+rep \d+ (block|dense): wall\s+([\d.]+) s.*entries \([^)]*\) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", l)
        if not m: continue
        if m[1] == "block": r["block_wall"].append(float(m[2]))
        else: r["dense_jac"].append(float(m[4])); r["dense_lu"].append(float(m[5]))
print("build  n  quantity      median   min     max")
for b in sorted(d):
    for k, v in d[b].items():
        print(f"{b}  {len(v):2d}  {k:11s} {st.median(v):7.4f} {min(v):7.4f} {max(v):7.4f}")
x = {k: st.median(v) for k, v in d["X"].items()}; z = {k: st.median(v) for k, v in d["Z"].items()}
for k in x: print(f"Z/X {k}: {z[k]/x[k]:.4f}")
if "Y" in d:
    y = {k: st.median(v) for k, v in d["Y"].items()}
    for k in x: print(f"Y/X {k}: {y[k]/x[k]:.4f}   Z/Y {k}: {z[k]/y[k]:.4f}")
