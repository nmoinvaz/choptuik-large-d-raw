# outdiff_files.py OLD NEW: win2's outdiff.py rule (every number found by its regex, compared as text then as float) on two files
import re, sys
NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')
old, new = open(sys.argv[1], encoding='utf-8', errors='replace').read(), open(sys.argv[2], encoding='utf-8', errors='replace').read()
a, b = NUM.findall(old), NUM.findall(new)
if len(a) != len(b):
    print(f"different count of numbers: old {len(a)}, new {len(b)}"); sys.exit()
nd, worst = 0, 0.0
for x, y in zip(a, b):
    if x == y: continue
    nd += 1; fx, fy = float(x), float(y)
    worst = max(worst, abs(fx - fy) / max(abs(fx), abs(fy), 1e-300))
print(f"count {len(a)}, differ {nd}, max_rel {worst!r}")
