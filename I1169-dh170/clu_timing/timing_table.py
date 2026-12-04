"""Median time per n and new/old ratio from the timing logs: python3 -I timing_table.py FILE [FILE ...]

A line is `<old|new> run<k> n <n> <t> us (...)` (timing.log) or, in the runs files, a `run <k> <old|new> ...` header
followed by `n <n> <t> us (...)` lines.
"""
import re
import statistics
import sys
from collections import defaultdict

for path in sys.argv[1:]:
    t = defaultdict(list)
    who = None
    for line in open(path):
        m = re.match(r"(old|new) run\d+ n\s+(\d+)\s+([\d.]+) us", line)
        if m:
            t[(m[1], int(m[2]))].append(float(m[3]))
            continue
        m = re.match(r"run \d+ (old|new) ", line)
        if m:
            who = m[1]
            continue
        m = re.match(r"n\s+(\d+)\s+([\d.]+) us", line)
        if m and who:
            t[(who, int(m[1]))].append(float(m[2]))
    print(path)
    print("   n   runs   old us   new us   new/old")
    for n in sorted({k[1] for k in t}):
        o, w = statistics.median(t[("old", n)]), statistics.median(t[("new", n)])
        print(f"{n:4d} {len(t[('old', n)]):3d}/{len(t[('new', n)]):<3d} {o:9.1f} {w:9.1f} {w / o:8.3f}")
