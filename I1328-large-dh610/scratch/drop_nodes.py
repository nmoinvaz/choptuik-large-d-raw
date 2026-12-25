"""drop_nodes.py STATE OUT LAST: the .rts state without its nodes past LAST (the unknowns of the others unchanged,
so nothing is integrated or rounded)."""
import sys

src, out, last = sys.argv[1], sys.argv[2], float(sys.argv[3])
L = open(src).read().split("\n")
h = {l.split()[0]: i for i, l in enumerate(L[:8]) if l}
M, nodes = int(L[h["M"]].split()[1]), [float(v) for v in L[h["nodes"]].split()[1:]]
i0 = h["n"] + 1
n = int(L[h["n"]].split()[1])
z = L[i0:i0 + n]
keep = [x for x in nodes if x <= last + 1e-9]
assert n == M * (3 + 7 * len(nodes) + 4) + 1 and L[h["n"]].startswith("n ")
z = z[:M * (3 + 7 * len(keep))] + z[M * (3 + 7 * len(nodes)):]
L[h["nodes"]] = "nodes " + " ".join(repr(x) for x in keep)
L[h["n"]] = f"n {len(z)}"
open(out, "w").write("\n".join(L[:i0] + z) + "\n")
print(out, keep, len(z))
