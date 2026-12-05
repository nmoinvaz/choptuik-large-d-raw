import sys, re, importlib.util, os
sys.path.insert(0, '/home/sprite/out1224')
from classify import C
spec = importlib.util.spec_from_file_location('d_readers', '/home/sprite/w1224/hp/d_readers.py'); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
root = '/home/sprite/w1224'
tabs = D.tables_of(root)
lines = ["REGISTRY = {"]
for f in sorted(C):
    c, rows, note = C[f]
    t = D.read(root, f)
    n = len(D.scan_text(t, tabs)) if t is not None else 0
    lines.append(f"    {f!r}: ({c!r}, {rows!r}, {n}, {note!r}),")
lines.append("}")
src = open('/home/sprite/w1224/hp/d_readers.py').read()
a = src.index('# REGISTRY-BEGIN\n') + len('# REGISTRY-BEGIN\n'); b = src.index('# REGISTRY-END')
open('/home/sprite/w1224/hp/d_readers.py', 'w').write(src[:a] + "\n".join(lines) + "\n" + src[b:])
print(len(C), "entries")
