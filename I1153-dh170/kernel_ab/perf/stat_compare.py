#!/usr/bin/env python3
"""Counters of the Y and W perf stat runs at each thread count, IPC and W/Y.
usage: python3 stat_compare.py Y_t4.stat W_t4.stat Y_t1.stat W_t1.stat"""
import re, sys
def load(f):
    d = {}
    for l in open(f):
        m = re.match(r"\s+([\d,]+)\s+(cycles|instructions|cache-references|cache-misses|LLC-loads|LLC-load-misses):u\s+\((\d+\.\d+)%\)", l)
        if m: d[m[2]] = int(m[1].replace(",", "")); d[m[2] + "_cov"] = float(m[3])
        m = re.match(r"\s+([\d.]+) seconds (time elapsed|user)", l)
        if m: d[m[2]] = float(m[1])
    d["IPC"] = d["instructions"] / d["cycles"]
    d["LLC miss rate"] = d["LLC-load-misses"] / d["LLC-loads"]
    return d
keys = ["cycles", "instructions", "IPC", "cache-references", "cache-misses", "LLC-loads", "LLC-load-misses", "LLC miss rate", "user", "time elapsed"]
for t, (fy, fw) in zip((4, 1), ((sys.argv[1], sys.argv[2]), (sys.argv[3], sys.argv[4]))):
    y, w = load(fy), load(fw)
    print(f"== --threads {t}")
    print(f"{'':18s}{'Y':>18s}{'W':>18s}{'W/Y':>8s}")
    for k in keys:
        f = (lambda v: f"{v:18,d}") if isinstance(y[k], int) else (lambda v: f"{v:18.4f}")
        print(f"{k:18s}{f(y[k])}{f(w[k])}{w[k]/y[k]:8.3f}")
    print("coverage (share of the run each event was counted, multiplexed): " + ", ".join(f"{k} {y[k+'_cov']:.0f}/{w[k+'_cov']:.0f}%" for k in keys[:8] if k + "_cov" in y))
