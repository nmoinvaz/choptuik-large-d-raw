#!/usr/bin/env python3
"""Top symbols of two flat perf reports and the change from the first to the second.
usage: python3 top_compare.py Y_full.txt Y_samples W_full.txt W_samples"""
import re, sys
def load(f):
    d = {}
    for l in open(f):
        m = re.match(r"\s+([\d.]+)%\s+\[(.)\]\s+(.*?)\s*$", l)
        if m: d[m[3]] = d.get(m[3], 0) + float(m[1])
    return d
def short(s):
    s = re.sub(r"multidouble::simd::backend::", "", s)
    s = re.sub(r"multidouble::dual::plain::", "", s)
    return s if len(s) <= 150 else s[:147] + "..."
y, w = load(sys.argv[1]), load(sys.argv[3])
ny, nw = float(sys.argv[2]), float(sys.argv[4])
for name, d in (("Y", y), ("W", w)):
    print(f"== {name}: top 15 by self share")
    for i, (s, p) in enumerate(sorted(d.items(), key=lambda kv: -kv[1])[:15], 1):
        print(f"{i:2d} {p:6.2f}%  {short(s)}")
print("== symbols by change in share from Y to W (percentage points), with samples (share x total)")
rows = [(w.get(s, 0) - y.get(s, 0), s) for s in set(y) | set(w)]
for dp, s in sorted(rows, reverse=True)[:8]:
    print(f"{dp:+6.2f} pt  Y {y.get(s,0):6.2f}% ({y.get(s,0)*ny/100:8.0f})  W {w.get(s,0):6.2f}% ({w.get(s,0)*nw/100:8.0f})  {short(s)}")
print("... largest falls")
for dp, s in sorted(rows)[:3]:
    print(f"{dp:+6.2f} pt  Y {y.get(s,0):6.2f}% ({y.get(s,0)*ny/100:8.0f})  W {w.get(s,0):6.2f}% ({w.get(s,0)*nw/100:8.0f})  {short(s)}")
