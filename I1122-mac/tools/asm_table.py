#!/usr/bin/env python3
"""Tables of res/*.json: target x variant totals, and per probe lane/arith calls and sizes."""
import json, os, sys
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("RES", "res"))
variants = sys.argv[1].split(",") if len(sys.argv) > 1 else ["base", "A"]
targets = ["x64", "v3", "arm"]
R = {}
for v in variants:
    for t in targets:
        p = os.path.join(d, f"{v}_{t}.json")
        if os.path.exists(p):
            R[(v, t)] = json.load(open(p))
print("Whole multidouble crate (every function of the lib's asm)\n")
print("| target | variant | functions | instructions | lane calls | arith calls | largest fn |")
print("|---|---|---:|---:|---:|---:|---:|")
for t in targets:
    for v in variants:
        if (v, t) in R:
            x = R[(v, t)]["lib"]
            print(f"| {t} | {v} | {x['functions']} | {x['insts']} | {x['lane']} | {x['arith']} | {x['max_insts']} |")
print("\nPer dispatched probe: lane calls / arith calls / instructions of the closure / largest ymm fn\n")
probes = sorted(next(iter(R.values()))["probes"]) if R else []
for t in targets:
    if not any((v, t) in R for v in variants):
        continue
    print(f"\n{t}\n")
    print("| probe | " + " | ".join(f"{v} lane/arith/insts/max_ymm" for v in variants) + " |")
    print("|---|" + "---|" * len(variants))
    for p in probes:
        if p.endswith("_native"):
            continue
        cells = []
        for v in variants:
            x = R.get((v, t), {}).get("probes", {}).get(p)
            cells.append(f"{x['lane']}/{x['arith']}/{x['insts']}/{x['max_ymm']}" if x else "n/a")
        print(f"| {p[6:]} | " + " | ".join(cells) + " |")
    print("\nnative entry (Native backend, no dispatch)\n")
    print("| probe | " + " | ".join(f"{v} lane/arith/insts/max" for v in variants) + " |")
    print("|---|" + "---|" * len(variants))
    for p in probes:
        if not p.endswith("_native"):
            continue
        cells = []
        for v in variants:
            x = R.get((v, t), {}).get("probes", {}).get(p)
            cells.append(f"{x['lane']}/{x['arith']}/{x['insts']}/{x['max_insts']}" if x else "n/a")
        print(f"| {p[6:-7]} | " + " | ".join(cells) + " |")
