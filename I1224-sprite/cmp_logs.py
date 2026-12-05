#!/usr/bin/env python3
"""Compare two logs token by token: python3 cmp_logs.py A B [--max=N]. Reports numeric tokens whose printed digits differ, with the value difference."""
import re, sys
a = open(sys.argv[1]).read().splitlines(); b = open(sys.argv[2]).read().splitlines()
NUM = re.compile(r"[-+]?(?:\d+\.\d+|\d+\.|\.\d+|\d+)(?:[eE][-+]?\d+)?")
nl = 0; nt = 0; ndiff = 0; shown = 0
if len(a) != len(b): print(f"line counts differ: {len(a)} vs {len(b)}")
for i, (x, y) in enumerate(zip(a, b), 1):
    tx, ty = NUM.findall(x), NUM.findall(y)
    nl += 1
    if x == y: nt += len(tx); continue
    if len(tx) != len(ty):
        print(f"line {i}: token counts differ\n  A {x[:160]}\n  B {y[:160]}"); continue
    for u, v in zip(tx, ty):
        nt += 1
        if u != v:
            ndiff += 1
            try: d = float(v) - float(u)
            except ValueError: d = float('nan')
            if shown < int(next((s[6:] for s in sys.argv if s.startswith('--max=')), 400)):
                print(f"  line {i}: {u} -> {v}  (diff {d:+.2e})   [{x[:48].strip()}]"); shown += 1
print(f"{nl} lines, {nt} numeric tokens, {ndiff} differ in printed digits")
