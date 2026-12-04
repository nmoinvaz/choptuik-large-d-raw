"""python3 cmp_hashes.py OLD NEW: the lines of two la_chain_hashes.py outputs that differ (ids and file names), and the ALL lines."""
import sys

def rows(p):
    d, allh = {}, None
    for ln in open(p):
        if ln.startswith("#"):
            continue
        if ln.startswith("ALL "):
            allh = ln.split()[1]
            continue
        f = ln.split()
        d[(f[0], f[3] if f[2] == "file" else "stdout")] = (f[-1] if f[-1].endswith("stored") else "", f[4] if f[2] == "file" else f[4])
    return d, allh

(a, aa), (b, ab) = rows(sys.argv[1]), rows(sys.argv[2])
print(f"old {len(a)} rows, new {len(b)} rows; only in old {sorted(set(a) - set(b))}, only in new {sorted(set(b) - set(a))}")
for k in sorted(set(a) & set(b)):
    if a[k] != b[k]:
        print(f"{k[0]:5s} {k[1]:36s} {a[k][1][:12]} {a[k][0]:8s} -> {b[k][1][:12]} {b[k][0]}")
print("ALL", (aa or "-")[:16], "->", (ab or "-")[:16])
