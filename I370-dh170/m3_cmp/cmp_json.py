#!/usr/bin/env python3
"""cmp_json.py A.json B.json: compare two JSON files leaf by leaf, ignoring the wall-clock keys (sec, sec_per_step, ray_sec).
Exit 0 if no leaf differs, 1 otherwise. Prints the count and the first differences."""
import json
import sys

SKIP = {"sec", "sec_per_step", "ray_sec"}


def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP:
                yield from leaves(v, p + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, p + f"[{i}]")
    else:
        yield p, x


a = dict(leaves(json.load(open(sys.argv[1]))))
b = dict(leaves(json.load(open(sys.argv[2]))))
d = sorted(k for k in a.keys() | b.keys() if a.get(k, "<absent>") != b.get(k, "<absent>"))
print(f"{len(a)} and {len(b)} leaves, {len(d)} differ")
for k in d[:8]:
    print("  ", k, str(a.get(k, "<absent>"))[:70], "|", str(b.get(k, "<absent>"))[:70])
sys.exit(1 if d else 0)
