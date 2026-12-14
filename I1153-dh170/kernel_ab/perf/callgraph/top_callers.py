#!/usr/bin/env python3
"""Direct callers of a symbol from a `perf report --no-children --call-graph=callee --stdio` file: the depth-1 children
of the symbol's tree with their self-time shares of the whole run, the share left in unlisted callers, and the first
hp or multishoot function at or above each (the function above the library frame).
usage: python3 top_callers.py <file>..."""
import re, sys
for f in sys.argv[1:]:
    print("==", f.split("/")[-1])
    lines = [l.rstrip("\n") for l in open(f) if not l.startswith("#") and l.strip()]
    for blk_start, l in enumerate(lines):
        m = re.match(r"\s+([\d.]+)%\s+python", l)
        if not m: continue
        total = float(m[1]); print(f"  symbol row {total}% of all samples")
        j = blk_start + 1
        callers = []
        while j < len(lines) and not re.match(r"\s+[\d.]+%\s+python", lines[j]):
            lj = lines[j]; mm = re.search(r"(\|--|--)([\d.]+)%--(.*)$", lj)
            if mm and not lj.lstrip().startswith("---"):
                callers.append((mm.start(1) - (mm[1] == '--'), float(mm[2]), mm[3], j))
            j += 1
        if not callers: continue
        d1 = min(c[0] for c in callers)
        shown = [c for c in callers if c[0] == d1]
        for _, sh, name, k in shown:
            print(f"    {sh:5.2f}%  ({100*sh/total:4.1f}% of the symbol)  {name[:150]}")
        print(f"    listed {sum(c[1] for c in shown):.2f}% of {total}% = {100*sum(c[1] for c in shown)/total:.0f}%")
