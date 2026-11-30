#!/usr/bin/env python3
"""mkpr.py BASE NEW: the asm tables of a PR body from res/BASE_*.json and res/NEW_*.json (run in asm/)"""
import json, sys
base, new = sys.argv[1:3]
T = [("x86-64, runtime dispatch", "x64"), ("x86-64-v3", "v3"), ("aarch64", "arm")]
J = lambda v, t: json.load(open(f"res/{v}_{t}.json"))
print("| target | instructions | largest function | lane calls | arithmetic calls |")
print("|---|---|---|---|---|")
for name, t in T:
    c, d = J(base, t)["lib"], J(new, t)["lib"]
    print(f"| {name} | {c['insts']:,} to {d['insts']:,} | {c['max_insts']:,} to {d['max_insts']:,} | {c['lane']} to {d['lane']} | {c['arith']} to {d['arith']} |")
print()
print("| dispatched probe | lane calls, x86-64 | lane calls, x86-64-v3 |")
print("|---|---|---|")
a64, b64, a3, b3 = J(base, "x64"), J(new, "x64"), J(base, "v3"), J(new, "v3")
for k in sorted(a64["probes"]):
    if k.endswith("_native"):
        continue
    x = [a64["probes"][k]["lane"], b64["probes"][k]["lane"], a3["probes"].get(k, {}).get("lane", 0), b3["probes"].get(k, {}).get("lane", 0)]
    if any(x):
        print(f"| `{k[6:]}` | {x[0]} to {x[1]} | {x[2]} to {x[3]} |")
bad = [k for t in ("x64", "v3", "arm") for k, v in J(new, t)["probes"].items() if v["lane"] and not k.startswith("probe_mullow") and not k.startswith("probe_relaxed")]
print("\nprobes other than the series ones with a lane call:", bad or "none")
