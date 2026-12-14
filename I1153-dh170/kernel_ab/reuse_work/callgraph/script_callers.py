#!/usr/bin/env python3
"""Direct callers of a leaf symbol from `perf script -F ip,sym` (one sample per blank-line block, leaf frame first).
Used when `perf report --call-graph=callee` aborts (double free) on the file.
usage: perf script -i X.data -F ip,sym | python3 script_callers.py <leaf-symbol-substring>..."""
import sys, re, collections
leafs = sys.argv[1:]
total = 0; cnt = {l: collections.Counter() for l in leafs}; n = {l: 0 for l in leafs}
def flush(fr):
    global total
    if not fr: return
    total += 1
    for l in leafs:
        if l in fr[0]:
            n[l] += 1
            cnt[l][fr[1] if len(fr) > 1 else "(none)"] += 1
fr = []
for line in sys.stdin:
    line = line.strip()
    if not line:
        flush(fr); fr = []; continue
    m = re.match(r"[0-9a-f]+ (.*)$", line)
    fr.append(m[1] if m else line)
flush(fr)
print(f"samples {total}")
for l in leafs:
    print(f"== {l}: {n[l]} samples = {100*n[l]/total:.2f}% of all")
    cum = 0
    for name, c in cnt[l].most_common(8):
        cum += c
        print(f"   {100*c/total:5.2f}% ({100*c/max(n[l],1):4.1f}% of the symbol)  {name[:160]}")
    print(f"   listed {100*cum/max(n[l],1):.0f}% of the symbol")
