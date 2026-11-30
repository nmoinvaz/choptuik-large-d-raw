#!/usr/bin/env python3
"""mkcomment_tables.py: target x variant tables for the #1122 comment, from res/ (Mac, rustc 1.94.0) and res_dh/ (dh370, rustc 1.99.1)."""
import json
SERIES = ("mullow_", "relaxed_")
def load(d, v, t): return json.load(open(f"{d}/{v}_{t}.json"))
def hot(j):
    return {k[6:]: p["lane"] for k, p in j["probes"].items() if p["lane"] and not k.endswith("_native") and not k[6:].startswith(SERIES)}
rows = [("Mac, rustc 1.94.0", "res", [("base", "B51"), ("A", "A"), ("B+", "F51")]),
        ("dh370, rustc 1.99.1", "res_dh", [("base", "base"), ("A", "A"), ("B+", "FBP")])]
TG = [("x64", "x86-64, runtime dispatch"), ("v3", "x86-64-v3"), ("arm", "aarch64")]
print("| rustc | target | variant | instructions | largest function | lane calls | arithmetic calls | hot probes with a lane call |")
print("|---|---|---|---:|---:|---:|---:|---|")
for host, d, vs in rows:
    for t, tn in TG:
        if d == 'res_dh' and t == 'arm': continue
        for vn, v in vs:
            try: j = load(d, v, t)
            except FileNotFoundError: continue
            L = j["lib"]; h = hot(j)
            print(f"| {host} | {tn} | {vn} | {L['insts']:,} | {L['max_insts']:,} | {L['lane']} | {L['arith']} | {len(h)}{' (' + ', '.join(sorted(h)) + ')' if h else ''} |")
