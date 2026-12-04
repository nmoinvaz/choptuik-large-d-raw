"""difleaves.py UNIT FILE [N]: the JSON leaves of a unit's output that differ from the stored file."""
import json, os, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1158/solver/proof")
import step5_compare as sc
import audit_run as ar
u, f = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
new = os.path.join("new", u, f.replace("/", "__"))
old = os.path.join("/home/nathan/Source/choptuik-1158/solver/proof", f)
a, b = sc.load_leaves(new), sc.load_leaves(old)
k = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and not ar.TIMEKEY.search(str(k)))
def rel(x):
    r = ar.relmax(str(a.get(x)), str(b.get(x))) if x in a and x in b else None
    return -1 if r is None else r
k.sort(key=rel, reverse=True)
print(len(k), "leaves differ, largest relative first")
for x in k[:n]:
    print(f"  {rel(x):.2g} {x}: new {str(a.get(x))[:70]} stored {str(b.get(x))[:70]}")
