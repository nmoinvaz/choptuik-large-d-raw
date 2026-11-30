#!/usr/bin/env python3
"""cmp_same.py A B TARGET...: per target, how many probes of B have the same instruction count and lane calls as A's
(probes only in one of them are counted apart), the library totals, and the probes of B with more lane calls than A"""
import json, sys
a, b = sys.argv[1:3]
for t in sys.argv[3:]:
    A = json.load(open(f"res/{a}_{t}.json")); B = json.load(open(f"res/{b}_{t}.json"))
    ks = [k for k in B["probes"] if k in A["probes"]]
    same = sum(1 for k in ks if A["probes"][k]["insts"] == B["probes"][k]["insts"] and A["probes"][k]["lane"] == B["probes"][k]["lane"])
    more = [(k, A["probes"][k]["lane"], B["probes"][k]["lane"]) for k in ks if B["probes"][k]["lane"] > A["probes"][k]["lane"]]
    li = lambda d: (d["lib"]["insts"], d["lib"]["lane"], d["lib"]["functions"])
    print(f"{a} vs {b} [{t}]: probes {len(ks)} same {same}; more lane calls {len(more)} {more[:3]}; "
          f"lib (insts, lane, functions) {li(A)} -> {li(B)}")
