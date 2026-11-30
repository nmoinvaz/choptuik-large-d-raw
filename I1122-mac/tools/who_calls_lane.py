#!/usr/bin/env python3
"""Functions (hash-stripped paths) that hold out-of-line lane calls in one run's asm, with total calls and instances.
    python3 who_calls_lane.py RUNDIR TARGET [--min N]"""
import asm_analyze as a, glob, collections, sys
d, tgt = sys.argv[1], sys.argv[2]
F = {}
for p in glob.glob(f"{d}/target/{tgt}/release/deps/*.s"):
    F.update(a.parse(p))
agg = collections.defaultdict(lambda: [0, 0, 0, set()])
for n, f in F.items():
    lc = [c for c in f["calls"] if a.klass(c)[0] == "lane"]
    if not lc:
        continue
    k = a.demangle(n)
    agg[k][0] += len(lc); agg[k][1] += 1; agg[k][2] += f["insts"]
    for c in lc: agg[k][3].add(a.demangle(c).split("::")[-1])
rows = sorted(agg.items(), key=lambda kv: -kv[1][0])
print(f"{len(rows)} distinct paths, {sum(v[0] for v in agg.values())} lane calls in {sum(v[1] for v in agg.values())} functions")
for k, v in rows[: int(sys.argv[sys.argv.index('--top')+1]) if '--top' in sys.argv else 40]:
    print(f"{v[0]:6d} calls {v[1]:3d} inst {v[2]:7d} insts  {k[-150:]}")
